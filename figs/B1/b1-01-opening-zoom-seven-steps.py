"""B1, Chapter 1, fig:cel-opening. Seven frames, each ten times nearer: grain of salt, hair, skin cell with two bacteria, one bacterium,
ribosomes, proteins in water, molecules of water. Each frame is 2.4 times as wide as its bar."""

import numpy as np
from _b1 import STRUT, page
from _b1_01 import (
    ACROSS,
    RIBOSOME,
    WATER_WIDTH,
    ball,
    bar,
    ribosome,
    rod,
    scatter,
    water,
    wet,
)
from chb.figlib import FULL, figure
from chb.figlib.tikz import BACK, FILL

COLOURS = "real"
W, H, GAP = 3.05, 2.6, 0.4
UNIT = W / 2.4                                        # cm for the bar of each frame
SKIN, EDGE = "#F3D3BE", "#B98A6E"
ROWS = 4.35, 0.5


def frame(c, k):
    """The lower left corner of frame k, 0 to 6."""
    return (0.02 + k * (W + GAP), ROWS[0]) if k < 4 else ((k - 4) * (W + GAP) + 0.5 * (W + GAP), ROWS[1])


def cut(pts, x, y):
    """A polygon cut to the frame at (x, y)."""
    for axis, limit, sign in ((0, x, 1), (0, x + W, -1), (1, y, 1), (1, y + H, -1)):
        out = []
        for p, q in zip(pts, pts[1:] + pts[:1], strict=True):
            a, b = sign * (p[axis] - limit), sign * (q[axis] - limit)
            if a >= 0:
                out.append(p)
            if (a >= 0) != (b >= 0):
                t = a / (a - b)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        pts = out
    return pts


def cells(c, x, y, size, seed):
    """Skin as flat cells: six-sided pieces, a little uneven."""
    rng = np.random.default_rng(seed)
    moved = {}

    def corner(p):
        key = (round(p[0], 3), round(p[1], 3))
        if key not in moved:
            moved[key] = (p[0] + rng.normal(0, 0.05 * size), p[1] + rng.normal(0, 0.05 * size))
        return moved[key]

    r = size / 2
    for i in range(-1, int(W / (1.5 * r)) + 2):
        for j in range(-1, int(H / (1.732 * r)) + 2):
            mx, my = x + 1.5 * r * i, y + 1.732 * r * (j + 0.5 * (i % 2))
            pts = [corner((mx + r * np.cos(a), my + r * np.sin(a))) for a in np.radians(range(0, 360, 60))]
            pts = cut(pts, x, y)
            if len(pts) > 2:
                c.polygon(pts, fill=SKIN, color=EDGE, width=0.5, layer=FILL)


def hair(c, x, y, wide, p, q):
    """A hair from the edge point p to q, both as shares of the frame, with its width in centimetres."""
    a, b = np.array([x + p[0] * W, y + p[1] * H]), np.array([x + q[0] * W, y + q[1] * H])
    u = (b - a) / np.linalg.norm(b - a)
    n = np.array([-u[1], u[0]]) * wide / 2
    pts = cut([tuple(v) for v in (a - u + n, b + u + n, b + u - n, a - u - n)], x, y)
    c.polygon(pts, fill="#6B4A33", color="#3B2719", width=0.5)


@figure("b1-01-opening-zoom-seven-steps", size=(FULL, 3.0), kind="drawing",
        alt="Seven square frames in two rows. A grain of salt beside a hair, bar 1 mm. The hair over flat skin cells, bar 100 µm. The corner of one skin cell with two small rods, bar 10 µm. One rod, bar 1 µm. Many small dots and some large round bodies, bar 100 nm. Eight round proteins among dots of water, bar 10 nm. Molecules of water with one red and two white balls, bar 1 nm. A small dark square in each frame marks the part that the next frame shows.")
def f(c):
    page(c, FULL, 3.0)
    names = ("a grain of salt", "a hair", "skin, two bacteria", "one bacterium", "inside: ribosomes", "proteins in water", "molecules of water")
    bars = ("1 mm", "100 µm", "10 µm", "1 µm", "100 nm", "10 nm", "1 nm")
    spots = [(0.72, 0.42), (0.86, 0.55), (0.62, 0.62), (0.5, 0.6), (0.7, 0.6), (0.45, 0.62)]
    for k in range(7):
        x, y = frame(c, k)
        if k < 3:
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], fill=SKIN, color=None, layer=BACK)
        elif k in (3, 4, 5, 6):
            c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], fill="#EEF5FB" if k > 3 else "#F2F3F5", color=None, layer=BACK)
        if k == 0:                                    # 0.5 mm of salt, a hair of 0.07 mm
            hair(c, x, y, 0.07 * UNIT, (0.45, 0.0), (0.95, 0.85))
            a, s = np.array([x + 0.55, y + 1.45]), 0.5 * UNIT
            c.polygon([a, a + (s, 0), a + (s, s), a + (0, s)], fill="#FFFFFF", color="ink", width=0.7)
            c.polygon([a + (0, s), a + (s, s), a + (s + 0.2, s + 0.17), a + (0.2, s + 0.17)], fill="#EDEFF2", color="ink", width=0.7)
            c.polygon([a + (s, 0), a + (s + 0.2, 0.17), a + (s + 0.2, s + 0.17), a + (s, s)], fill="#D5DAE0", color="ink", width=0.7)
        if k == 1:                                    # cells of 40 µm, the hair of 70 µm
            cells(c, x, y, 0.40 * UNIT, 4)
            hair(c, x, y, 0.70 * UNIT, (0.05, 0.0), (0.55, 1.0))
        if k == 2:                                    # one cell of 40 µm is larger than the frame: its edge and a corner
            for shift, fill in (((0, 0), SKIN), ((1.55, 0.2), "#EFC9B1")):
                pts = [(x - 2 + shift[0], y - 1), (x + 0.9 + shift[0], y - 1), (x + 0.75 + shift[0], y + 0.9), (x + 1.15 + shift[0], y + 2.1),
                       (x + 0.7 + shift[0], y + 2.45 + shift[1]), (x - 2 + shift[0], y + 2.6 + shift[1])]
                if shift == (0, 0):
                    continue
                c.polygon(cut(pts, x, y), fill=fill, color=EDGE, width=0.8, layer=FILL)
            for px, py, turn in ((0.62, 0.62, 20), (0.36, 0.45, 75)):
                rod(c, x + px * W, y + py * H, 0.2 * UNIT, 0.1 * UNIT, "#8A97A6", "#374151", width=0.5, turn=turn)
        if k == 3:
            rod(c, x + 0.5 * W, y + 0.56 * H, 2 * UNIT, UNIT, "#B9C2CC", "#374151", width=1.0)
        if k == 4:                                    # 240 nm by 204 nm: 35 proteins for 2500 nm² of a slice
            s = UNIT / 100
            large = scatter(11, 240, 204, RIBOSOME, 5, inside=True)
            for a, b in large:
                ribosome(c, x + a * s, y + b * s, s, k=0.55, width=0.5)
            small = scatter(round(35 / 2500 * 240 * 204), 240, 204, ACROSS, 6, first=[(a, b, RIBOSOME) for a, b in large], inside=True)
            for a, b in small:
                c.circle((x + a * s, y + b * s), ACROSS / 2 * s, n=12, fill="#4F9393", color=None)
        if k == 5:                                    # 24 nm by 20.5 nm
            s = UNIT / 10
            at = scatter(7, 24, 20.4, ACROSS, 9, inside=True)
            for a, b in at:
                ball(c, x + a * s, y + b * s, ACROSS / 2 * s)
            wet(c, x, y, x + W, y + H, WATER_WIDTH * s, [(x + a * s, y + b * s, ACROSS / 2 * s) for a, b in at])
        if k == 6:                                    # 2.4 nm by 2.05 nm, the middles at least 0.25 nm apart
            s = UNIT
            rng = np.random.default_rng(3)
            for a, b in scatter(41, 2.4, 2.05, 0.25, 12, inside=True):
                water(c, x + a * s, y + b * s, s, turn=rng.uniform(0, 360))
        c.polygon([(x, y), (x + W, y), (x + W, y + H), (x, y + H)], color="ink", width=0.9)
        c.text((x + W / 2, y + H), STRUT + names[k], pos="above", gap=1)
        bar(c, x + 0.35, y - 0.26, UNIT, bars[k])
        if k < 6:
            (px, py), q = spots[k], W / 20
            m = (x + px * W, y + py * H)
            c.polygon([(m[0] - q, m[1] - q), (m[0] + q, m[1] - q), (m[0] + q, m[1] + q), (m[0] - q, m[1] + q)], color="#BE123C", width=1.4)
