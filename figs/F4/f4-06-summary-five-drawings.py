"""F4, Chapter 6, fig:dep-summary. One sugar, beta-D-glucose, in the five drawings of the chapter."""

import math

import numpy as np
from _f4_06 import bond, clear, clock, cross, draw_chair, group, haworth, ladder, page, polar, ring_groups

from chb.figlib import FULL, figure

GROUPS = ring_groups("structures/beta-d-glucose.yaml", (7, 6, 5, 4, 3, 2))
BIG = {k: {w: n for w, n in two.items() if n != "H"} for k, two in GROUPS.items()}
WAY = ladder("structures/glucose-open.yaml", (2, 3, 5, 7, 9, 11))


def _look():
    """The groups of carbon 2 and of carbon 3 on the clock, for an eye at carbon 2: from the places of the ideal chair with
    corner 2 high. The upright groups are the hydrogens, because each OH points outward."""
    r, z = math.sqrt(8 / 9), 1 / 6

    def corner(k):
        a, s = math.radians(60 - 60 * k), 1 if k % 2 == 0 else -1
        u = np.array([math.cos(a), math.sin(a), 0])
        return r * u + (0, 0, s * z), np.array([0, 0, s]), r * u - (0, 0, s / 3)

    d = corner(3)[0] - corner(2)[0]
    d /= np.linalg.norm(d)
    up = np.array([0, 0, 1]) - d[2] * d
    right = np.cross(d, up)
    out = []
    for k, near, name in ((2, 1, "1"), (3, 4, "4")):
        p, upright, outward = corner(k)
        two = GROUPS[k]
        assert two["up" if upright[2] > 0 else "down"] == "H"
        turn = [round(math.degrees(math.atan2(v @ right, v @ up))) % 360 for v in (corner(near)[0] - p, outward, upright)]
        out.append((("C", turn[0], name), ("OH", turn[1], ""), ("H", turn[2], "")))
    return out


@figure("f4-06-summary-five-drawings", size=(FULL, 3.5), aspect="auto", kind="structure",
        alt="Glucose, C6H12O6, five times. As a hexagon with wedges: O at the upper right, OH up, down, up, down at carbons 1 to 4 "
            "and CH2OH up at carbon 5. As a ring of Haworth with the same words. As a chair with all large groups outward. Along the bond "
            "from carbon 2 to carbon 3, with the two OH groups 60 degrees apart. As a ladder: right, left, right, right.")
def summary_five_drawings(c):
    page(c, FULL, 3.5, low=0.0)
    # wedges: a hexagon that is seen from above, with the numbers with the clock
    o, r = np.array([2.1, 6.45]), 0.85
    ring = [o + polar(30 - 60 * k, r) for k in range(6)]
    box0 = group(c, ring[0], "O")
    for k in range(6):
        a, b = ring[k], ring[(k + 1) % 6]
        u = (b - a) / r
        c.segment(a + (clear(a, b, box0) * u if k == 0 else 0), b - (clear(b, a, box0) * u if k == 5 else 0), width=1.0)
        if k:
            (way, name), = BIG[k].items()
            q = ring[k] + polar(30 - 60 * k, 0.75)
            box = group(c, q, name, "left" if k in (3, 4) else "right")
            bond(c, ring[k], q - clear(q, ring[k], box) * polar(30 - 60 * k), "w" if way == "up" else "h")
    haworth(c, (6.75, 6.45), GROUPS, size=1.1)
    draw_chair(c, (10.9, 6.45), BIG, size=1.2, letters={0: "O"}, line=1.1)
    # the bond from carbon 2 to carbon 3, seen from carbon 2: corner 2 is high, corner 3 is low
    o = np.array([4.0, 2.0])
    front, back = _look()
    for names, inner in ((back, 0.45), (front, 0.0)):
        for name, a, mark in names:
            d = clock(a)
            q = o + 0.98 * d
            box = group(c, q, name, "left" if d[0] < -0.35 else "right")
            c.segment(o + inner * d, q - clear(q, o, box) * d, width=1.0)
            if mark:
                c.text(q + (0.2, 0.17), mark, color="mutedtext")
    c.circle(o, 0.45, width=1.0)
    cross(c, (9.6, 3.05), [("H", "OH") if w == "right" else ("OH", "H") for w in WAY], "CHO", "CH2OH", arm=0.72, step=0.66, end=0.62)
    for x, y, words in ((2.1, 4.1, "wedges"), (6.75, 4.1, "Haworth"), (10.9, 4.1, "chair"), (4.0, 0.3, "along carbons 2 and 3"),
                        (11.8, 2.0, "Fischer, open")):
        c.text((x, y), words, color="accent")
