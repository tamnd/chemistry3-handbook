"""The mill of T1: the streams for 100 tonnes of cane, and the one layout that the figures of the mill share."""

from _t1 import FILL, FIBRE, MARK, MUD, SUGAR, WATER, arrow, tint, words
from _t1_flowsheet import Sheet, Streams, diamond

W, S, F, O = "water", "sugar", "fibre", "other"
CANE = {W: 70, S: 14, F: 14, O: 2}
MILL = Streams({1: CANE, 2: CANE, 3: CANE, 4: {W: 20}, 5: {W: 14, S: 1, F: 14}, 6: {W: 76, S: 13, O: 2}, 7: {W: 3, O: 1},
                8: {W: 73, S: 13, O: 1}, 9: {W: 65}, 10: {W: 8, S: 13, O: 1}, 11: {W: 6.8}, 12: {W: 3.2, S: 19, O: 4},
                13: {W: 2, S: 6, O: 3}, 14: {W: 1, S: 2, O: 1}, 15: {W: 0.2, S: 11}, 16: {W: 0.2}, 17: {S: 11}})
for _in, _out in (([1], [2]), ([2], [3]), ([3, 4], [5, 6]), ([6], [7, 8]), ([8], [9, 10]), ([10, 13], [11, 12]),
                  ([12], [13, 14, 15]), ([15], [16, 17]), ([1, 4], [5, 7, 9, 11, 14, 16, 17])):
    MILL.close(_in, _out, tol=1e-9)
THREADS = {W: WATER, S: SUGAR, F: FIBRE, O: MUD}

BOXES = {"pile": (1.75, 5.5, "pile up"), "cut": (4.3, 5.5, "cut"), "press": (6.85, 5.5, "press"), "clean": (9.4, 5.5, "clean"),
         "boil": (11.95, 5.5, "boil down"), "burn": (9.2, 7.7, "burn"), "crystals": (2.3, 1.7, "make crystals"),
         "spin": (6.0, 1.7, "spin"), "dry": (9.35, 1.7, "dry")}
WIDE = {"crystals": 2.2, "boil": 1.6}
WAYS = {1: [(0.1, 5.5), (1.025, 5.5)], 2: [(2.475, 5.5), (3.575, 5.5)], 3: [(5.025, 5.5), (6.125, 5.5)],
        4: [(6.85, 3.95), (6.85, 5.1)], 5: [(6.85, 5.9), (6.85, 7.7), (8.475, 7.7)], 6: [(7.575, 5.5), (8.675, 5.5)],
        7: [(9.4, 5.1), (9.4, 3.95)], 8: [(10.125, 5.5), (11.15, 5.5)], 9: [(12.35, 5.9), (12.35, 7.5)],
        10: [(11.95, 5.1), (11.95, 3.4), (0.45, 3.4), (0.45, 1.7), (1.2, 1.7)], 11: [(2.3, 1.3), (2.3, 0.3)],
        12: [(3.4, 1.7), (5.275, 1.7)], 13: [(6.0, 2.1), (6.0, 2.8), (2.9, 2.8), (2.9, 2.1)], 14: [(6.0, 1.3), (6.0, 0.3)],
        15: [(6.725, 1.7), (8.625, 1.7)], 16: [(9.35, 2.1), (9.35, 2.95)], 17: [(10.075, 1.7), (11.6, 1.7)]}
SMOKE = [(9.2, 8.1), (9.2, 8.95)]
HEAT = [(9.925, 7.7), (11.45, 7.7), (11.45, 5.9)]


def boxes(c):
    s = Sheet(c)
    for key, (x, y, text) in BOXES.items():
        s.unit(key, x, y, text, w=WIDE.get(key, 1.45), h=0.8)
    return s


def sides(points, offset):
    """The way through the points, moved to its left by offset. All parts of the way run along the page or across it."""
    n = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        d = abs(x1 - x0) + abs(y1 - y0)
        n.append((-(y1 - y0) / d, (x1 - x0) / d))
    out = [(points[0][0] + offset * n[0][0], points[0][1] + offset * n[0][1])]
    for p, a, b in zip(points[1:-1], n, n[1:]):
        out.append((p[0] + offset * (a[0] + b[0]), p[1] + offset * (a[1] + b[1])))
    out.append((points[-1][0] + offset * n[-1][0], points[-1][1] + offset * n[-1][1]))
    return out


def bands(c, n, scale):
    """The stream n as coloured bands side by side, each as wide as its tonnes times scale (centimetres)."""
    left = MILL.total(n) * scale / 2
    for sub, colour in THREADS.items():
        w = MILL[n].get(sub, 0) * scale
        if not w:
            continue
        a, b = sides(WAYS[n], left), sides(WAYS[n], left - w)
        c.path([*a, *reversed(b)], closed=True, color=colour, width=0.3, fill=tint(colour, 0.35), layer=FILL)
        left -= w


__all__ = ["BOXES", "HEAT", "MARK", "MILL", "SMOKE", "THREADS", "WAYS", "arrow", "bands", "boxes", "diamond", "words"]
