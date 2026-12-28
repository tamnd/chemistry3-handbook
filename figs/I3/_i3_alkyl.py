"""Shared by the figures of I3, Chapter 5: a metal with a chain, hydrogen atoms that one can follow, empty places and arrows.

    metal(c, (2.0, 2.0), "Cu")
    chain(c, (2.0, 2.0), ((0, 1.1), (0.95, 1.6)))      # an ethyl group: the alpha and the beta carbon from the metal
    empty(c, (3.2, 2.0))                                 # a dashed square with the word

Hydrogen atoms that take part are filled, the others are open. Run the file to check the shape of the methyl compound.
"""

import math

from _i3 import CARBON, DISC, EDGE, EMPTY, HYDROGEN, say
from _i3_complex import Mol, add, unit

from chb.figlib import tint

STICK = "#7B8797"


def metal(c, p, word="M", r=0.38, size="normalsize"):
    c.circle(p, r, fill=DISC, color=EDGE, width=1.2)
    c.label(p, rf"\mathrm{{{word}}}", pos="center", gap=0, size=size)


def line(c, p, q, n=1, gap=0.11, colour=STICK, width=1.9, dash="solid"):
    d = math.dist(p, q)
    w = (-(q[1] - p[1]) / d, (q[0] - p[0]) / d)
    for k in range(n):
        s = gap * (k - (n - 1) / 2)
        c.segment((p[0] + s * w[0], p[1] + s * w[1]), (q[0] + s * w[0], q[1] + s * w[1]), color=colour, width=width, dash=dash)


def carbon(c, p, r=0.24, word="C", size="footnotesize"):
    c.circle(p, r, fill=tint(CARBON, 0.72), color=CARBON, width=1.1)
    c.label(p, word if word.startswith("\\") else rf"\mathrm{{{word}}}", pos="center", gap=0, size=size)


def hydrogen(c, p, on=False, r=0.19, size="footnotesize"):
    c.circle(p, r, fill=HYDROGEN if on else "white", color=HYDROGEN, width=1.2)
    c.label(p, r"\mathrm{H}", pos="center", gap=0, size=size, color="white" if on else "ink")


def group(c, p, word, colour=EDGE, w=None, h=0.42, size="small"):
    """A group of atoms as its formula on a white field, so that a line ends at it."""
    w = w or 0.17 * len(word.replace("_", "")) + 0.16
    c.rounded_rect(p[0] - w / 2, p[1] - h / 2, p[0] + w / 2, p[1] + h / 2, 0.06, color=None, fill="white")
    c.label(p, rf"\mathrm{{{word}}}", pos="center", gap=0, size=size, color=colour)


def empty(c, p, r=0.27, word=True, below=True, size="footnotesize"):
    c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], fill="white", color=EMPTY, width=1.5, dash="dashed")
    if word:
        say(c, p[0], p[1] - r - 0.22 if below else p[1] + r + 0.22, "empty", size=size, color=EMPTY)


def at(o, *way):
    return (o[0] + way[0], o[1] + way[1])


def polar(o, angle, far):
    a = math.radians(angle)
    return (o[0] + far * math.cos(a), o[1] + far * math.sin(a))


def hs(c, p, angles, far=0.46, on=(), r=0.17):
    """Hydrogen atoms round a carbon at p in the directions angles; on are those that are filled. Draw the carbon afterwards."""
    for k, a in enumerate(angles):
        q = polar(p, a, far)
        line(c, p, q, width=1.5)
        hydrogen(c, q, k in on, r)


# --- six methyl groups on tungsten: a prism with a wide and a narrow triangle

WIDE, NARROW, FAR = 95.5, 76.5, 2.12                                    # degrees, the middle of 94 to 97 and of 75 to 78; angstroms, ideal


def lean(angle):
    """The angle between the axis and three equal bonds that have this angle to each other."""
    return math.degrees(math.asin(math.sqrt((1 - math.cos(math.radians(angle))) / 1.5)))


def hexamethyl(hydrogens=True):
    """0 W, then C, or C and three H, for the wide triangle above and the narrow one below."""
    m = Mol().atom("W", (0, 0, 0))
    for sign, angle in ((1, WIDE), (-1, NARROW)):
        t = math.radians(lean(angle))
        for a in (90, 210, 330):
            b = math.radians(a)
            u = (math.sin(t) * math.cos(b), math.sin(t) * math.sin(b), sign * math.cos(t))
            methyl(m, 0, u, FAR, hydrogens, 60 if sign > 0 else 0)
    return m


def methyl(m, where, way, far, hydrogens=True, turn=0.0):
    p, u = m.atoms[where][1], unit(way)
    top = add(p, u, far)
    m.atom("C", top, where)
    k = len(m.atoms) - 1
    if hydrogens:
        h = (0, 0, 1) if abs(u[2]) < 0.9 else (1, 0, 0)
        v = unit(add(h, u, -sum(s * t for s, t in zip(h, u, strict=True))))
        w = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        for a in (0, 120, 240):
            b = math.radians(a + turn)
            d = add(add(tuple(0.334 * s for s in u), v, 0.943 * math.cos(b)), w, 0.943 * math.sin(b))
            m.atom("H", add(top, d, 1.09), k)
    return m


def check():
    m = hexamethyl(False)
    p = [q for k, q in m.atoms if k == "C"]
    angle = lambda a, b: math.degrees(math.acos(sum(s * t for s, t in zip(unit(a), unit(b), strict=True))))
    assert abs(angle(p[0], p[1]) - WIDE) < 1e-6 and abs(angle(p[3], p[4]) - NARROW) < 1e-6
    assert min(angle(p[k], p[k + 3]) for k in range(3)) > 70
    print("the alkyls of I3: checked")


if __name__ == "__main__":
    check()
