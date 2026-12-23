"""Shared by the figures of A2, Chapter 7: the measured traces of the BMRB, a proton in its cloud, plain axes, squared paper with
triangles, molecules with tags at their hydrogens, and the large ring of eighteen carbon atoms.

    s = Sheet(c, (0.7, 12.8, 1, 4), 10.2, 3.2, "proton", range(4, 11), AXIS)
    trace(c, s, 597, cut=0.3, hide=((3.6, 3.2),))        the measured curve, cut above 0.3 of its tallest point
    proton_in_cloud(c, 3, 2, 1.0, 0.8)                   a nucleus in a cloud; the last number is how thick it is, from 0 to 1
"""

import csv
import math
from pathlib import Path

import numpy as np
from _a2 import GREY, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_spectra import Sheet, proton

from chb.figlib import FULL, figure, molecules, spectra

WIDE = 13.46
CLOUD, FIELD, ALIEN, SECOND, LINE = "#0F766E", "#B45309", "#BE123C", "#4D7C0F", "#1F2328"
AXIS = "shift of the proton in ppm"
DATA = Path(__file__).resolve().parents[2] / "data/A2/bmrb-protons/extract"
Signal = spectra.Signal


def points(record):
    """The measured curve of a record as two arrays, shift and height, from left to right on the sheet."""
    with open(DATA / f"trace-{record:06d}.csv", encoding="utf-8") as f:
        rows = [(float(r["shift_ppm"]), float(r["height"])) for r in csv.DictReader(f)]
    rows.sort(reverse=True)
    return np.array([r[0] for r in rows]), np.array([r[1] for r in rows])


def shifts(record, solvent=None):
    """The rows (shift, hydrogens, names of the atoms) of a record in signals.csv, the largest shift first."""
    with open(DATA / "signals.csv", encoding="utf-8") as f:
        rows = [(float(r["shift_ppm"]), int(r["hydrogens"]), r["atoms"]) for r in csv.DictReader(f)
                if int(r["record"][-6:]) == record and solvent in (None, r["solvent"])]
    return sorted(rows, reverse=True)


def trace(c, s, record, cut=1.0, top=0.9, hide=(), colour=PROTON, width=0.9, every=1):
    """The measured curve of a record on the sheet s. The height `cut` of the curve reaches `top` of the sheet, and higher points are
    cut off. hide are pairs (left, right) that stay flat."""
    x, y = points(record)
    keep = (x <= s.left) & (x >= s.right)
    x, y = x[keep], np.clip(y[keep], 0, cut) / cut * top
    for a, b in hide:
        y[(x <= a) & (x >= b)] = 0
    pts = [(s.x(x[0]), s.y(y[0]))]                            # flat stretches need no points
    for i in range(1, len(x) - 1):
        if max(abs(y[i] - y[i - 1]), abs(y[i + 1] - y[i])) > 0.002 or i % 40 == 0:
            pts.append((s.x(x[i]), s.y(y[i])))
    c.path([*pts, (s.x(x[-1]), s.y(y[-1]))], color=colour, width=width)


def nucleus(c, x, y, r=0.13):
    """The proton: a ring in the colour of its witness."""
    c.circle((x, y), r, color=PROTON, fill="white", width=2.2)


def proton_in_cloud(c, x, y, r, thick):
    """A proton in a cloud of electrons. thick runs from 0, nearly nothing, to 1, dark. The cloud is a drawing and no computed density."""
    for k in range(6):
        c.circle((x, y), r * (1 - k / 6), color=None, fill=tint(CLOUD, 1 - 0.14 * thick * (k + 1)))
    c.circle((x, y), r, color=CLOUD, width=0.6, dash="dotted")
    nucleus(c, x, y)


def axes(c, box, xs, ys, xticks, yticks, xname, yname, xdigits=None, ydigits=None):
    """Two plain axes. Gives a function that turns a pair of values into a place in centimetres."""
    x0, x1, y0, y1 = box
    at = lambda u, v: (x0 + (u - xs[0]) / (xs[1] - xs[0]) * (x1 - x0), y0 + (v - ys[0]) / (ys[1] - ys[0]) * (y1 - y0))
    c.path([(x0, y1), (x0, y0), (x1, y0)], color="ink", width=0.7)
    for t in xticks:
        c.tick(at(t, ys[0]), (0, 1), length=5)
        c.text((at(t, 0)[0], y0 - 0.32), STRUT + (f"{t:g}" if xdigits is None else f"{t:.{xdigits}f}"), color="mutedtext")
    for t in yticks:
        c.tick(at(xs[0], t), (1, 0), length=5)
        c.text((x0 - 0.15, at(0, t)[1]), STRUT + (f"{t:g}" if ydigits is None else f"{t:.{ydigits}f}"), pos="left", gap=0, color="mutedtext")
    c.text(((x0 + x1) / 2, y0 - 0.85), STRUT + xname)
    c.text((x0 - 0.1, y1 + 0.32), STRUT + yname, pos="right", gap=0)
    return at


def paper(c, x0, x1, y0, y1, step=0.25):
    """Squared paper."""
    pale = "#CBD5E1"
    for k in range(round((x1 - x0) / step) + 1):
        c.segment((x0 + k * step, y0), (x0 + k * step, y1), color=pale, width=0.35 if k % 4 else 0.7)
    for k in range(round((y1 - y0) / step) + 1):
        c.segment((x0, y0 + k * step), (x1, y0 + k * step), color=pale, width=0.35 if k % 4 else 0.7)


def triangle(c, x, y0, base, height, step=0.25, colour=PROTON):
    """A signal as a triangle, with its middle at x. base and height are in squares. Gives its area in squares."""
    w = base * step / 2
    c.polygon([(x - w, y0), (x + w, y0), (x, y0 + height * step)], color=colour, fill=tint(colour, 0.75), width=1.1)
    return base * height / 2


def tag(c, x, y, word, colour=PROTON, r=0.24):
    """A round tag with a letter."""
    c.circle((x, y), r, color=colour, fill="white", width=1.0)
    c.text((x, y), STRUT + word, color=colour)


def draw(c, name, x, y, bond=0.75, letters=(), h=(), highlight=(), color=None):
    """The skeletal formula of structures/name.yaml with its middle at (x, y). Gives the drawing, for its atoms from 1."""
    mol = molecules.structure(f"structures/{name}.yaml")
    show = mol.with_hydrogens(h) if h else mol
    xy = np.asarray(show.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, show, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, letters=letters,
                              highlight=highlight, color=color)


def outward(d, name, n):
    """The direction in the drawing d of structures/name.yaml that leads from atom n into the widest gap between its bonds."""
    mol = molecules.structure(f"structures/{name}.yaml")
    here = np.asarray(d.atom(n), float)
    ways = []
    for b in mol.bonds:
        if n - 1 in (b.a, b.b):
            v = np.asarray(d.atom((b.b if b.a == n - 1 else b.a) + 1), float) - here
            ways.append(math.atan2(v[1], v[0]))
    ways.sort()
    gaps = [((ways[(i + 1) % len(ways)] - w) % (2 * math.pi) or 2 * math.pi, w) for i, w in enumerate(ways)]
    gap, w = max(gaps, key=lambda g: round(g[0], 6))
    return np.array([math.cos(w + gap / 2), math.sin(w + gap / 2)])


def letters_at(c, d, name, tags, far=0.45):
    """Round tags beside the atoms of a drawing: tags are (number of the atom, letter, colour)."""
    for n, word, ink in tags:
        tag(c, *(np.asarray(d.atom(n), float) + far * outward(d, name, n)), word, ink)


RING, TWO = 1.397, 0.64                  # angstroms: the radius of the ring, and the height of each of the two circles of current


def loop_field(r, y, n=120):
    """The field of two circles of current above and below the ring, at the distance r from the axis and the height y, in the plane of
    the page. It points down in the middle. The unit does not matter here."""
    a = 2 * np.pi * (np.arange(n) + 0.5) / n
    lx, lz, out = -RING * np.sin(a), RING * np.cos(a), np.zeros(2)
    for h in (TWO, -TWO):
        dx, dy, dz = r - RING * np.cos(a), y - h, -RING * np.sin(a)
        d3 = (dx * dx + dy * dy + dz * dz) ** 1.5
        out += [np.sum(-lz * dy / d3), np.sum((lz * dx - lx * dz) / d3)]
    return out


def field_line(start, step=0.05, most=700):
    """The closed line of the ring current's field that goes down at the distance start from the axis. Points (r, y) in angstroms, in
    the direction of the field."""
    p, low = np.array([start, 0.0]), [np.array([start, 0.0])]
    unit = lambda q: loop_field(*q) / np.linalg.norm(loop_field(*q))
    for k in range(most):
        q = p + step * unit(p + step / 2 * unit(p))
        if k > 5 and p[1] * q[1] <= 0 and q[0] > RING:
            low.append(p + p[1] / (p[1] - q[1]) * (q - p))
            break
        p = q
        low.append(p)
    low = np.array(low)
    return np.concatenate([low, (low * [1, -1])[::-1][1:]])


def large_ring():
    """[18]Annulene as the outer path of six hexagons round one: the places of its carbon atoms in units of a bond, and for each
    the place of its hydrogen and whether this is inside."""
    out = []
    for k in range(6):                                         # the hexagon number k with its middle at sqrt(3) from the centre
        a = math.radians(60 * k)
        m = math.sqrt(3) * np.array([math.cos(a), math.sin(a)])
        for d in (-30, 30):
            out.append(tuple(np.round(m + [math.cos(a + math.radians(d)), math.sin(a + math.radians(d))], 9)))
        joint = 2 * np.array([math.cos(a + math.radians(30)), math.sin(a + math.radians(30))])
        out.append(tuple(np.round(joint, 9)))
    ring = [np.array(p) for p in out]
    got = []
    for i, p in enumerate(ring):
        a, b = ring[i - 1], ring[(i + 1) % 18]
        assert abs(np.linalg.norm(p - a) - 1) < 1e-6
        u = 2 * p - a - b
        q = p + 0.78 * u / np.linalg.norm(u)
        got.append((p, q, np.linalg.norm(q) < np.linalg.norm(p)))
    assert sum(g[2] for g in got) == 6
    return got


def annulene(c, x, y, bond, hydrogens=True, outside=PROTON, inside=ALIEN):
    """[18]Annulene with its middle at (x, y). The hydrogens outside and inside have two colours."""
    ring = [(np.array([x, y]) + bond * p, np.array([x, y]) + bond * q, inner) for p, q, inner in large_ring()]
    for i, (p, q, inner) in enumerate(ring):
        n = ring[(i + 1) % 18][0]
        c.segment(p, n, color="ink", width=1.3)
        if i % 2:
            u = (n - p) / np.linalg.norm(n - p)
            side = np.array([-u[1], u[0]])
            side = side if np.dot(side, np.array([x, y]) - p) > 0 else -side
            c.segment(p + 0.13 * bond * side + 0.13 * bond * u, n + 0.13 * bond * side - 0.13 * bond * u, color="ink", width=1.0)
        if hydrogens:
            ink = inside if inner else outside
            c.segment(p, p + 0.62 * (q - p), color=ink, width=1.0)
            c.text(tuple(q), STRUT + "H", color=ink)


def share(t, t1):
    """The part of the full area after a pause of t with the time t1."""
    return 1 - math.exp(-t / t1)


__all__ = ["ALIEN", "AXIS", "CLOUD", "FIELD", "FULL", "GREY", "LINE", "PROTON", "RIGHT", "SECOND", "STRUT", "Sheet", "Signal", "WIDE",
           "WRONG", "annulene", "axes", "cross", "draw", "field_line", "figure", "hook", "large_ring", "letters_at", "loop_field", "math",
           "molecules", "np", "nucleus", "outward", "page", "paper", "points", "proton", "proton_in_cloud", "share", "shifts", "sign",
           "strip", "tag", "tint", "trace", "triangle"]
