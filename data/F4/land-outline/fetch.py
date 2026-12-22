#!/usr/bin/env python3
"""A small outline of the land for world maps, from Natural Earth 1:110m (public domain).

usage:
  python3 -I fetch.py FILE      write the outline to FILE. The download stays in memory
  python3 -I fetch.py --check   check the outline of this folder, without the network
"""

import csv
import json
import math
import os
import sys
import urllib.request

SOURCE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_land.geojson"
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "extract", "land.csv")
FAR, SMALL = 1.0, 12          # degrees and square degrees


def simple(p):
    """The line p without the points that are nearer than FAR to a straight line through the points that stay."""
    if len(p) < 3:
        return p
    (x0, y0), (x1, y1) = p[0], p[-1]
    long, most, k = math.hypot(x1 - x0, y1 - y0), 0, 0
    for i in range(1, len(p) - 1):
        x, y = p[i]
        off = abs((x1 - x0) * (y0 - y) - (x0 - x) * (y1 - y0)) / long if long else math.hypot(x - x0, y - y0)
        if off > most:
            most, k = off, i
    return simple(p[: k + 1])[:-1] + simple(p[k:]) if most > FAR else [p[0], p[-1]]


def area(p):
    return abs(sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(p, p[1:]))) / 2


def outline(land):
    out = []
    for feature in land["features"]:
        g = feature["geometry"]
        for poly in [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]:
            ring = [(round(q[0], 1), round(q[1], 1)) for q in poly[0]]
            if max(y for _, y in ring) >= -60 and area(ring) >= SMALL:
                half = len(ring) // 2
                out.append(simple(ring[: half + 1])[:-1] + simple(ring[half:]))
    return out


def check():
    rings = {}
    with open(HERE, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rings.setdefault(int(r["ring"]), []).append((float(r["lon"]), float(r["lat"])))
    assert len(rings) == 27 and sum(map(len, rings.values())) == 607
    for ring in rings.values():
        assert ring[0] == ring[-1] and all(-180 <= x <= 180 and -60 <= y <= 90 for x, y in ring)
    print("the outline is good")


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif len(sys.argv) == 2:
        with urllib.request.urlopen(SOURCE, timeout=60) as answer, open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["ring", "lon", "lat"])
            w.writerows([i, x, y] for i, ring in enumerate(outline(json.load(answer)), 1) for x, y in ring)
    else:
        sys.exit(__doc__)
