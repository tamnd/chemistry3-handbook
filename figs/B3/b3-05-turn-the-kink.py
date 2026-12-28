"""B3, Chapter 5, fig:dmg-turn-kink. The helix 1TTD, in angstroms, from data/B3/block-of-two-t/extract/places.csv. On the left it stands upright. On the right two pairs of neighbours are seen along the line in which their two planes meet, so that each ring is seen from its edge. The moving figure is interactive/turn-the-kink."""

import csv
import itertools
from pathlib import Path

import numpy as np
from _b3 import DNA, page, tint
from _b3_05 import HOT, words
from chb.figlib import FULL, figure

ROWS = list(csv.DictReader((Path(__file__).resolve().parents[2] / "data" / "B3" / "block-of-two-t" / "extract" / "places.csv").open(encoding="utf-8")))
PLACE = {(r["strand"], int(r["number"]), r["atom"]): np.array([float(r["y_A"]), float(r["z_A"]), float(r["x_A"])]) for r in ROWS}
RING = ("N1", "C2", "N3", "C4", "C5", "C6")
SOUND = "#0F6868"


def ring(strand, n):
    return np.array([PLACE[strand, n, a] for a in RING])


def plane(r):
    n = np.cross(r[2] - r[0], r[3] - r[1])
    return n / np.linalg.norm(n)


def lean(a, b):
    return np.degrees(np.arccos(min(1.0, abs(plane(a) @ plane(b)))))


def whole(c, x, y, scale, turn):
    k = np.radians(turn)
    m = np.array([[np.cos(k), 0, np.sin(k)], [0, 1, 0], [-np.sin(k), 0, np.cos(k)]])

    def at(p):
        u, v, w = m @ p
        return x + scale * u, y + scale * v, w
    parts = []
    for strand, ink in (("A", DNA), ("B", tint(DNA, 0.45))):
        way = [at(PLACE[k]) for k in sorted(PLACE) if k[0] == strand and k[2] == "P"]
        parts += [((a[2] + b[2]) / 2, "s", (a, b), ink) for a, b in itertools.pairwise(way)]
    for n in range(1, 13):
        a, b = at(PLACE["A", n, "C1'"]), at(PLACE["B", 13 - n, "C1'"])
        parts.append(((a[2] + b[2]) / 2 - 0.2, "b", (a, b), "#94A3B8"))
    for strand, n, ink in (("A", 8, HOT), ("A", 9, HOT), ("B", 6, SOUND), ("B", 7, SOUND)):
        r = [at(p) for p in ring(strand, n)]
        parts.append((sum(p[2] for p in r) / 6, "r", r, ink))
    for _, kind, pts, ink in sorted(parts, key=lambda q: q[0]):
        if kind == "r":
            c.polygon([p[:2] for p in pts], fill=tint(ink, 0.35), color=ink, width=1.2)
        else:
            c.segment(pts[0][:2], pts[1][:2], color="white", width=4.2)
            c.segment(pts[0][:2], pts[1][:2], color=ink, width=2.6 if kind == "s" else 1.8)


def close(c, x, y, scale, strand, ink, tied):
    """Two rings from the edge: the eye looks along the line in which the planes meet."""
    low, high = ring(strand, 8 if strand == "A" else 7), ring(strand, 9 if strand == "A" else 6)
    n = plane(low), plane(high)
    n = n[0], n[1] * np.sign(n[0] @ n[1])
    eye = np.cross(*n)
    eye /= np.linalg.norm(eye)
    up = n[0] + n[1]
    up = up / np.linalg.norm(up) * np.sign(up[1])
    side = np.cross(up, eye)
    if side @ (low[4] + low[5] - low[1] - low[2]) < 0:           # the ring of four stands on the left
        side = -side
    side = -side
    mid = (low.mean(0) + high.mean(0)) / 2

    def at(p):
        return x + scale * ((p - mid) @ side), y + scale * ((p - mid) @ up)
    for r in (low, high):
        c.polygon([at(p) for p in r], fill=tint(ink, 0.35), color=ink, width=2.0)
    if tied:
        for k in (4, 5):
            c.segment(at(low[k]), at(high[k]), color=ink, width=2.6)


@figure("b3-05-turn-the-kink", size=(FULL, 3.4), aspect="auto", kind="molecule-3d",
        alt="On the left a double helix of twelve pairs. In one strand two neighbouring rings are red and tied together; opposite them in the middle two sound neighbours are green. On the right both couples from the edge: the red rings open like a book at 28 degrees, and the green ones lie nearly flat on one another at 10 degrees.")
def turn_the_kink(c):
    page(c, FULL, 3.4)
    a, b = lean(ring("A", 8), ring("A", 9)), lean(ring("B", 6), ring("B", 7))
    if not (27 < a < 29 and 9 < b < 11):
        raise ValueError(f"the planes lean by {a:.1f} and {b:.1f}")
    whole(c, 3.0, 4.5, 0.17, 0)
    c.segment((0.3, 0.75), (2.0, 0.75), width=1.2)
    words(c, 0.3, 0.42, "1 nm", "right")
    close(c, 7.6, 5.6, 0.62, "A", HOT, True)
    close(c, 7.6, 2.4, 0.62, "B", SOUND, False)
    words(c, 9.9, 5.8, "the block:", "right")
    words(c, 9.9, 5.35, "28° apart", "right")
    words(c, 9.9, 2.6, "two sound T:", "right")
    words(c, 9.9, 2.15, "10° apart", "right")
