"""Shared by the two maps in the front matter of F6: places with a number, and roads with a word.

    marks(c, at, places)    places is a list of (number, longitude, latitude); numbers that would lie on each other are moved apart,
                            and a line joins each of them with its place. Gives the middle of each number.
The longitudes and latitudes are rounded to tenths of a degree or worse, as a schoolbook atlas gives them.
"""

import math

from _f6 import GREY, INK, SLIP, SOURCE, STRUT, TODAY, canvas, land

from chb.figlib import FULL, figure

W = 2.54 * FULL
R = 0.2


def marks(c, at, places, frame, wish=None):
    true = {n: at(lon, lat) for n, lon, lat in places}
    pos = {n: tuple(p[i] + (wish or {}).get(n, (0, 0))[i] for i in (0, 1)) for n, p in true.items()}
    x0, y0, x1, y1 = frame
    for _ in range(400):
        moved = False
        for a in pos:
            for b in pos:
                if a >= b:
                    continue
                dx, dy = pos[b][0] - pos[a][0], pos[b][1] - pos[a][1]
                d = math.hypot(dx, dy) or 1e-6
                need = 2 * R + 0.05
                if d < need:
                    k = (need - d) / 2 / d + 1e-4
                    if d < 1e-5:
                        dx, dy = 1.0, 0.3
                    pos[a] = pos[a][0] - k * dx, pos[a][1] - k * dy
                    pos[b] = pos[b][0] + k * dx, pos[b][1] + k * dy
                    moved = True
        for a, (x, y) in pos.items():
            pos[a] = min(x1 - R, max(x0 + R, x)), min(y1 - R, max(y0 + R, y))
        if not moved:
            break
    for n, p in pos.items():
        if math.dist(p, true[n]) > 0.03:
            c.segment(true[n], p, color=INK, width=0.7)
            c.circle(true[n], 0.05, n=12, color=INK, fill=INK, width=0.3)
    for n, p in pos.items():
        c.circle(p, R, n=36, color=INK, fill="white", width=0.9)
        c.text(p, STRUT + str(n), pos="center", gap=0, color=INK, size="footnotesize")
    return pos


def road(c, points, color, words=(), where=(0, 0), pos="center"):
    c.path(points, color=color, width=1.8, arrow="->")
    for k, line in enumerate([words] if isinstance(words, str) else words):
        c.text((where[0], where[1] - 0.33 * k), STRUT + rf"\textbf{{{line}}}", pos=pos, gap=0, color=color, size="footnotesize")


__all__ = ["FULL", "GREY", "INK", "SLIP", "SOURCE", "TODAY", "W", "canvas", "figure", "land", "marks", "road"]
