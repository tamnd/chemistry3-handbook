"""Shared by the figures of O1, Chapter 9 "E2 and E1": the tables of 1948, the colour of the hydrogen atom that leaves, molecules at a
place, Newman circles with letters, and the ring of six in space.

    d, at = put_sk(c, "2-bromobutane", 0.5, 2.0)         # a structure record with its left side at 0.5 and its middle at 2.0
"""

import math

import numpy as np
from _o1 import cross, hook
from _o1_08 import CENTRE, IN, OUT, RIGHT, WRONG, R, arrow, ball, crowd, dash, mark, mo, page, put, state, step, table, tint, way, words

from chb.figlib import molecules

GO = "#7C3AED"                                # the hydrogen atom that leaves as a proton; always with its letter
RT = R * 298.15e-3                            # kJ/mol at 25 °C
SHARES = {r["way"]: float(r["inner_percent"]) for r in table("elimination-1948", "two-alkenes")}
assert SHARES == {"E2": 71.1, "E1": 81.7}


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def put_sk(c, name, x, y, bond=0.75, **kw):
    """The skeletal formula of a record with its left side at x and its middle at y, and the place of each atom by its number."""
    d = put(c, lambda cc, p: molecules.skeletal(cc, record(name), p, bond, **kw), x, y)
    return d, d.atom


def number(c, x, y, k, r=0.22):
    c.circle((x, y), r, fill="white", color="ink", width=0.8)
    c.text((x, y), str(k))


def clock(deg, r=1.0):
    t = math.radians(90 - deg)
    return r * np.array([math.cos(t), math.sin(t)])


LETTERS = {"H": r"\mathrm{H}", "Br": r"\mathrm{Br}", "Cl": r"\mathrm{Cl}", "CH3": r"\mathrm{CH_3}", "Et": r"\mathrm{C_2H_5}", "Ph": r"\mathrm{Ph}"}
HUE = {"H": GO, "Br": OUT, "Cl": OUT}


def circle(c, o, front, back, angle, r=0.5, reach=1.12, gone="H", hide=()):
    """A Newman circle with three letters in front and three behind, each with the clock. The first one behind stands `angle` degrees from
    the first one in front. `gone` behind and the halogen in front get a light spot. Names in hide are drawn as empty rings."""
    o = np.asarray(o, float)
    near = min(angle % 120, 120 - angle % 120) < 5
    places = {}
    for names, start, inner, more in ((front, 0.0, 0.0, 0.0), (back, angle + (20 if near else 0), r, 0.34 if near else 0.0)):
        for k, what in enumerate(names):
            d = clock(start + 120 * k)
            end = o + (reach + more) * d
            wide = 0.19 + (0.06 if what in ("CH3", "Et") else 0.0) * abs(d[0])
            first = k == 0 and (what in ("Br", "Cl") or (inner and what == gone))
            c.segment(o + inner * d, end - wide * d, color="ink", width=1.0)
            if first:
                mark(c, end, HUE[what], 0.28)
            shift = np.array([0.15 * np.sign(d[0]) if what in ("CH3", "Et") and abs(d[0]) > 0.3 else 0.0, 0.0])
            c.label(end + shift, LETTERS[what], pos="center", color=HUE[what] if first else "ink")
            places[(bool(inner), k)] = end
    c.circle(o, r, color="ink", width=1.0)
    c.circle(o, 0.03, n=12, color="ink", fill="ink", width=0.2)
    return places


# ------------------------------------------------------------------------------------------------ the ring of six
def ring(turn=-12.0, tilt=14.0, scale=0.85, flip=False):
    """The chair in angstroms seen from the side. Gives a function (k, what) -> the place on the page about the middle of the ring:
    what is "c" for the carbon atom k (0 to 5), "up" for the end of its upright bond and "flat" for the end of the flat one, and the
    depth of each carbon atom. Upright bonds of even k point up, or down when flip is set."""
    s = -1 if flip else 1
    a, b = math.radians(turn), math.radians(tilt)

    def see(p):
        x, y, z = p
        u, v = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        return np.array([u, z * math.cos(b) + v * math.sin(b)]) * scale, -v

    def place(k, what="c", length=1.0):
        t = math.radians(60 * k)
        up = s * (1 if k % 2 == 0 else -1)
        c = np.array([1.45 * math.cos(t), 1.45 * math.sin(t), 0.25 * up])
        if what == "up":
            c = c + length * np.array([0, 0, up])
        elif what == "flat":
            c = c + length * np.array([0.943 * math.cos(t), 0.943 * math.sin(t), -up / 3])
        return see(c)

    return place


def chair(c, x, y, place, groups=(), width=1.1):
    """The chair with its middle at (x, y). groups are (k, "up" or "flat", letters, colour, length)."""
    o = np.array([x, y])
    at = {}
    for k in range(6):
        (p, u), (q, v) = place(k), place((k + 1) % 6)
        c.segment(o + p, o + q, color="ink", width=width * (1.9 if u + v > 1.6 else 1.0))
    for k, what, text, colour, length in groups:
        p, q = o + place(k)[0], o + place(k, what, length)[0]
        d = (q - p) / np.linalg.norm(q - p)
        c.segment(p, q, color=colour, width=width * (1.4 if colour != "ink" else 1.0))
        w = 0.17 + 0.075 * (len(text.replace("\\mathrm", "").replace("{", "").replace("}", "").replace("_", "")) - 1) * abs(d[0])
        e = q + d * w
        if colour != "ink":
            mark(c, e, colour, 0.25)
        c.label(e, text, pos="center", color=colour)
        at[(k, what)] = e
    return at


__all__ = ["CENTRE", "GO", "IN", "LETTERS", "OUT", "RIGHT", "RT", "SHARES", "WRONG", "arrow", "ball", "chair", "circle", "clock", "cross", "crowd", "dash",
           "hook", "mark", "number", "page", "put", "put_sk", "record", "ring", "state", "step", "table", "tint", "way", "words"]
