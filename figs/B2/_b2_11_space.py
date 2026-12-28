"""The measured places of data/B2/wheel-in-space for the figures of B2, Chapter 11, turned for the page.

    threads = places("motor-2xnd")             # {chain: (part, numbers of the places, points)}

The middle of the ring is at (0, 0, 0). The second number of a point is its height, with the outside above, so that the head is below. The first and the
third number lie in the plane of the wall. All in angstrom.
"""

import csv
import math
from functools import cache

import numpy as np

RING = "JQPONMLK"                                  # the eight teeth in their order around the axis


@cache
def places(name):
    threads = {}
    with open(f"data/B2/wheel-in-space/extract/{name}.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            part, numbers, points = threads.setdefault(r["chain"], (r["part"], [], []))
            numbers.append(int(r["place"]))
            points.append([float(r[k]) for k in "xyz"])
    raw = {k: (p, n, np.array(q)) for k, (p, n, q) in threads.items()}
    mid = np.array([raw[k][2].mean(0) for k in RING])
    centre = mid.mean(0)
    up = sum(np.cross(a - centre, b - centre) for a, b in zip(mid, np.roll(mid, -1, 0), strict=True))
    up /= np.linalg.norm(up)
    if np.concatenate([q for p, _, q in raw.values() if p in ("alpha", "beta")]).mean(0) @ up > centre @ up:
        up = -up
    aside = raw["W"][2].mean(0) - centre if "W" in raw else mid[0] - centre
    x = aside - (aside @ up) * up                  # the holder lies at the right
    x /= np.linalg.norm(x)
    axes = np.stack([x, up, np.cross(x, up)])
    return {k: (p, n, (q - centre) @ axes.T) for k, (p, n, q) in raw.items()}


def pieces(points, far=4.6):
    """A thread, cut where the entry has no places."""
    cut = [0, *(k + 1 for k in range(len(points) - 1) if math.dist(points[k], points[k + 1]) > far), len(points)]
    return [points[a:b] for a, b in zip(cut, cut[1:], strict=False) if b - a > 1]


def smooth(points, parts=3):
    """A smooth line through the points."""
    n, out = len(points), []
    for i in range(n - 1):
        a, p, q, b = points[max(0, i - 1)], points[i], points[i + 1], points[min(n - 1, i + 2)]
        out += [0.5 * (2 * p + (q - a) * t + (2 * a - 5 * p + 4 * q - b) * t * t + (3 * p - a - 3 * q + b) * t**3) for t in (k / parts for k in range(parts))]
    return np.array([*out, points[-1]])


__all__ = ["RING", "pieces", "places", "smooth"]
