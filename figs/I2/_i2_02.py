"""Shared by the figures of I2, Chapter 2: molecules turned in the plane, the coloured discs of the donor atoms, a lone pair as two dots,
the ring of a ligand on a metal in its true size, and complexes in space from data/I2/chelate-bite.

    d = put(c, molecule("glycinate"), (3, 2), bond=0.7, pairs="all")      # the middle of the drawing stands at (3, 2)
    discs(c, d, (1, 5))                                                   # the donor atoms 1 and 5 on their discs
    ring = chelate(196.8, 85.2, (149, 151, 149))                          # the ring of en in pm, with the metal at (0, 0)

A donor atom has the colour of its element and always its letter too, so that a figure reads in grey. Run the file to check the numbers.
"""

import csv
import math
import re
from dataclasses import replace
from pathlib import Path

from _i2 import DISC, METAL, RIGHT, STRUT, WRONG, cross, hook, page, tint

from chb.figlib import molecules
from chb.figlib.tikz import BACK, FILL

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/I2/chelate-bite/extract"
HUE = {"N": "#2563EB", "O": "#C2410C", "Cl": "#15803D", "C": "#334155", "S": "#A16207", "H": "#64748B"}
INK = "#1F2937"


def tex(formula, charge=""):
    """[Ni(en)3] as math. A number after a letter or a bracket goes down, a point becomes the raised one."""
    front, body = re.match(r"(cis-|trans-)?(.*)", formula).groups()
    body = re.sub(r"(?<=[A-Za-z)\]])(\d+)", r"_{\1}", body).replace(".", r"\cdot ").replace("mu-", r"\mu\text{-}")
    return (rf"\mathit{{{front[:-1]}}}\text{{-}}" if front else "") + r"\mathrm{" + body + "}" + (f"^{{{charge}}}" if charge else "")


def f(formula, charge=""):
    return f"${tex(formula, charge)}$"


def panel(c, x0, y0, x1, y1, title="", bold=False, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="light", width=1.0, fill=fill, layer=BACK)
    if title:
        c.text(((x0 + x1) / 2, y1 - 0.35), STRUT + (rf"\textbf{{{title}}}" if bold else title), color="ink" if bold else "mutedtext", gap=0)


def molecule(name):
    return molecules.structure(str(ROOT / "structures" / f"{name}.yaml"))


def put(c, mol, middle, bond=0.7, turn=0.0, flip=False, lewis=False, **kw):
    """The drawing of a record with its middle at a point, turned in the plane by an angle in degrees. flip changes left and right."""
    a, s = math.radians(turn), -1 if flip else 1
    xy = [(s * x * math.cos(a) - y * math.sin(a), s * x * math.sin(a) + y * math.cos(a)) for x, y in mol.xy]
    mx, my = (min(p[k] for p in xy) / 2 + max(p[k] for p in xy) / 2 for k in (0, 1))
    at = (middle[0] + bond * (xy[0][0] - mx), middle[1] + bond * (xy[0][1] - my))
    draw = molecules.lewis if lewis else molecules.skeletal
    return draw(c, replace(mol, xy=xy), at, bond, **kw)


def disc(c, p, element, r=0.2, k=0.68, layer=FILL):
    c.circle(p, r, fill=tint(HUE[element], k), color=HUE[element], width=0.8, layer=layer)


def discs(c, d, atoms, r=0.2):
    """The donor atoms of a drawing, by their numbers in the SMILES from 1, on coloured discs."""
    for n in atoms:
        disc(c, d.atom(n), d.mol.atoms[n - 1].symbol, r)


def unit(p, q):
    d = math.dist(p, q)
    return (q[0] - p[0]) / d, (q[1] - p[1]) / d


def along(p, q, s):
    """The point at the distance s from p in the direction of q."""
    u = unit(p, q)
    return p[0] + s * u[0], p[1] + s * u[1]


def bond(c, p, q, a=0.0, b=0.0, width=1.3, colour="ink", dash="solid", order=1, gap=0.07):
    """A bond that begins a after p and ends b before q."""
    u = unit(p, q)
    s, e = along(p, q, a), along(q, p, b)
    for k in range(order):
        w = (k - (order - 1) / 2) * 2 * gap
        c.segment((s[0] - w * u[1], s[1] + w * u[0]), (e[0] - w * u[1], e[1] + w * u[0]), color=colour, width=width, dash=dash)


def pair(c, p, way, r=0.3, colour=None, element="N", spread=0.055, size=1.5):
    """A lone pair at the distance r from p in the direction way (degrees). Gives its middle."""
    a = math.radians(way)
    m = (p[0] + r * math.cos(a), p[1] + r * math.sin(a))
    for s in (-1, 1):
        c.point((m[0] - s * spread * math.sin(a), m[1] + s * spread * math.cos(a)), color=colour or HUE[element], r=size)
    return m


def atom(c, p, word, element=None, r=0.27, size="footnotesize", k=0.72, charge=""):
    """A donor atom or a group as a tinted ball with its letters."""
    hue = HUE[element or word]
    c.circle(p, r, fill=tint(hue, k), color=hue, width=1.0)
    if word:
        c.label(p, tex(word, charge), pos="center", size=size, tick=True, gap=0)


def metal(c, p, word="M", r=0.32, size="footnotesize", charge=""):
    c.circle(p, r, fill=DISC, color=METAL, width=1.2)
    if word:
        c.label(p, tex(word, charge), pos="center", size=size, tick=True, gap=0)


def letter(c, p, word, element=None, size="small", white=True):
    """An atom as a letter on white, for a drawing with lines."""
    if white:
        c.circle(p, 0.15, fill="white", color=None)
    c.label(p, tex(word), pos="center", size=size, tick=True, gap=0, color=HUE[element] if element else "ink")


def number(c, p, k, colour=INK, r=0.17):
    """A small number in a dark disc, to join a word and a drawing."""
    c.circle(p, r, fill=colour, color=None)
    c.label(p, rf"\mathbf{{{k}}}", pos="center", size="footnotesize", color="white", tick=True, gap=0)


def arc_arrow(c, o, r, a0, a1, colour="ink", width=1.0):
    """An angle at o from a0 to a1 degrees, as a bow."""
    pts = [(o[0] + r * math.cos(math.radians(a0 + (a1 - a0) * k / 24)), o[1] + r * math.sin(math.radians(a0 + (a1 - a0) * k / 24)))
           for k in range(25)]
    c.path(pts, color=colour, width=width)


def bite(d, apart):
    """The angle at the metal in degrees, from the distance to a donor atom and the distance of the two donor atoms."""
    return 2 * math.degrees(math.asin(apart / 2 / d))


def chelate(d, angle, chain):
    """The flat ring of a ligand on a metal at (0, 0), as points in pm: donor, chain atoms, donor. The ring opens to the right and is its own
    mirror image. chain has the lengths of the bonds from donor to donor, three of them for one atom more than an edge, as (149, 151, 149)
    for en. The angles between the bonds of the chain are all alike."""
    h = math.radians(angle / 2)
    a = (d * math.cos(h), d * math.sin(h))
    n = len(chain)

    def walk(turn0, turn):
        pts, way = [a], turn0
        for s in chain:
            pts.append((pts[-1][0] + s * math.cos(way), pts[-1][1] + s * math.sin(way)))
            way -= turn
        return pts
    # the walk is its own mirror image when its middle bond or middle atom looks straight down
    lo, hi = 0.0, math.pi / 1.05
    want = -2 * a[1]
    for _ in range(80):                                 # the sum of the steps has to reach the other donor atom
        t = (lo + hi) / 2
        start = -math.pi / 2 + (n - 1) * t / 2
        dy = walk(start, t)[-1][1] - a[1]
        lo, hi = (t, hi) if dy < want else (lo, t)
    pts = walk(-math.pi / 2 + (n - 1) * t / 2, t)
    assert math.dist(pts[-1], (a[0], -a[1])) < 0.5, pts
    return pts


def places(record):
    """[(element, atom, part, (x, y, z) in pm)] of a record, with the metal at the origin."""
    with open(DATA / "places.csv", encoding="utf-8") as file:
        return [(r["element"], r["atom"], r["part"], (float(r["x_pm"]), float(r["y_pm"]), float(r["z_pm"])))
                for r in csv.DictReader(file) if r["record"] == str(record)]


def bites(record):
    """The angles, the distances and the N to N distances of a record: means over its rings."""
    with open(DATA / "bites.csv", encoding="utf-8") as file:
        rows = [r for r in csv.DictReader(file) if r["record"] == str(record)]
    def mean(k):
        return sum(float(r[k]) for r in rows) / len(rows)
    return (mean("metal_1_pm") + mean("metal_2_pm")) / 2, mean("angle_deg"), mean("apart_pm")


def turned(p, turn, tilt):
    """A point in space after a turn about the upright axis and a tilt toward the reader, in degrees: right, up, near. As chbSpace.view."""
    a, b = math.radians(turn), math.radians(tilt)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    return x, p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)


def space(c, o, atoms, sticks, turn, tilt, scale, eye=2600):
    """Balls and sticks in space, from the back to the front. atoms has (place in pm, letters, colour, radius in cm), sticks has pairs of
    numbers of atoms and a colour. A ball further back is paler. Gives the places on the page."""
    at = [turned(p, turn, tilt) for p, *_ in atoms]
    near = max(p[2] for p in at) or 1.0
    spot = [(o[0] + scale * x * eye / (eye - z), o[1] + scale * y * eye / (eye - z)) for x, y, z in at]
    size = [r * eye / (eye - p[2]) for (_, _, _, r), p in zip(atoms, at, strict=True)]
    parts = []
    for i, j, colour in sticks:
        if math.dist(spot[i], spot[j]) > 0.05:
            u = [b - a for a, b in zip(atoms[i][0], atoms[j][0], strict=True)]
            long = math.hypot(*u)
            ends = [turned([a + s * v for a, v in zip(atoms[i][0], u, strict=True)], turn, tilt)
                    for s in (0.7 * atoms[i][3] / scale / long, 1 - 0.7 * atoms[j][3] / scale / long)]
            p, q = ((o[0] + scale * x * eye / (eye - z), o[1] + scale * y * eye / (eye - z)) for x, y, z in ends)
            parts.append(((at[i][2] + at[j][2]) / 2, "s", (p, q, colour)))
    for k, (_, word, colour, _) in enumerate(atoms):
        parts.append((at[k][2], "a", (k, word, colour)))
    for z, kind, what in sorted(parts, key=lambda t: t[0]):
        if kind == "s":
            p, q, colour = what
            c.segment(p, q, color="white", width=4.2)
            c.segment(p, q, color=colour, width=2.4 if z > -0.35 * near else 1.7)
        else:
            k, word, colour = what
            c.circle(spot[k], size[k], fill=tint(colour, 0.5 if z > -0.35 * near else 0.72), color=colour, width=1.1)
            hidden = any(at[j][2] > z and math.dist(spot[j], spot[k]) < size[j] + 0.1 for j in range(len(atoms)) if j != k)
            if word and not hidden:
                c.label(spot[k], tex(word), pos="center", size="footnotesize", tick=True, gap=0)
    return spot


def flat(points):
    """Points in space as points of the plane through the origin that fits them best: the first direction is the middle of all points."""
    m = [sum(p[k] for p in points) / len(points) for k in range(3)]
    s = math.hypot(*m)
    u = [x / s for x in m]
    w = max(points, key=lambda p: math.hypot(*(a - sum(x * y for x, y in zip(p, u, strict=True)) * b for a, b in zip(p, u, strict=True))))
    g = sum(x * y for x, y in zip(w, u, strict=True))
    v = [a - g * b for a, b in zip(w, u, strict=True)]
    s = math.hypot(*v)
    v = [x / s for x in v]
    return [tuple(sum(x * y for x, y in zip(p, e, strict=True)) for e in (u, v)) for p in points]


def check():
    assert abs(bite(213.2, 279.6) - 81.95) < 0.02 and round(bite(227.0, 286.3), 1) == 78.2
    d, a, w = bites(2300357)
    assert (round(d, 1), round(a, 1), round(w, 1)) == (213.2, 81.9, 279.6)
    en = chelate(196.8, 85.2, (149, 151, 149))
    assert abs(math.dist(en[0], en[-1]) - 266.4) < 0.4 and abs(math.dist(en[1], en[2]) - 151) < 0.01
    assert len(places(1525674)) == 28 and len(places(9009874)) == 7
    print("Chapter 2 of I2: checked")


__all__ = ["BACK", "DATA", "FILL", "HUE", "INK", "METAL", "RIGHT", "STRUT", "WRONG", "along", "arc_arrow", "atom", "bite", "bites", "bond", "chelate",
           "check", "cross", "disc", "discs", "f", "flat", "hook", "letter", "metal", "molecule", "number", "page", "pair", "panel", "places", "put",
           "space", "tex", "tint", "turned", "unit"]

if __name__ == "__main__":
    check()
