"""The two structures of B3 Chapter 7 as bands through their phosphorus atoms, from data/B3/splicing-structures/extract.

    rows("lariat")                                   (chain, number, unit, atom) -> (x, y, z) in angstroms
    turned(p, 30, -20)                               the place p after a turn around the upright axis and a tilt; the third number points to you
    band(points, ink, width)                         the pieces of a band for paint(); points are (number, place), and a gap in the numbers stays open
    paint(c, parts)                                  draws the pieces from the back to the front
"""

import csv
import itertools
import math
from pathlib import Path

from _b3 import tint

DATA = Path(__file__).resolve().parents[2] / "data" / "B3" / "splicing-structures" / "extract"


def rows(name):
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return {(r["chain"], int(r["number"]), r["unit"], r["atom"]): (float(r["x_A"]), float(r["y_A"]), float(r["z_A"])) for r in csv.DictReader(f)}


def turned(p, turn, tilt):
    a, b = math.radians(turn), math.radians(tilt)
    x, y, z = p
    u, w = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    return u, y * math.cos(b) - w * math.sin(b), y * math.sin(b) + w * math.cos(b)


def band(points, ink, width, pale=None):
    """pale(depth) lightens a piece that lies far behind."""
    out = []
    for (n, a), (m, b) in itertools.pairwise(points):
        if m == n + 1:
            z = (a[2] + b[2]) / 2
            out.append((z, "band", a, b, tint(ink, pale(z)) if pale else ink, width))
    return out


def ball(p, r, fill, edge):
    return p[2] + 0.5, "ball", p, r, fill, edge


def paint(c, parts, x, y, scale):
    for part in sorted(parts, key=lambda q: q[0]):
        if part[1] == "band":
            _, _, a, b, ink, width = part
            p, q = (x + scale * a[0], y + scale * a[1]), (x + scale * b[0], y + scale * b[1])
            c.segment(p, q, color="white", width=width + 1.4)
            c.segment(p, q, color=ink, width=width)
        else:
            _, _, a, r, fill, edge = part
            c.circle((x + scale * a[0], y + scale * a[1]), r, fill=fill, color=edge, width=0.8)
