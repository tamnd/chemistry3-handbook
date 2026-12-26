"""Shared by the figures of T1, Chapter 5: the loop with its four points and seven streams, bands that turn corners, a small plot,
and the bottle. All in centimetres. The numbers of the loop are those of Table E (_t1_numbers.LOOP).
"""

from _t1 import BACK, FILL, GONE, GREY, LINE, MARK, MASS, ROUND, WATER, arrow, tint, words
from _t1_flowsheet import Streams, diamond
from _t1_mill import sides
from _t1_numbers import LOOP

NH3 = "#0F766E"                      # the ammonia, and each product that leaves the loop
ARGON = "#8F5B00"                    # what collects
N, H, A, P = "N2", "H2", "Ar", "NH3"
_at = LOOP[10]
_rest = {k: v for k, v in _at["after"].items() if k != P}
_purge = {k: v * _at["purge"] / sum(_rest.values()) for k, v in _rest.items()}
S = Streams({1: {N: 24.75, H: 74.25, A: 1.0}, 2: _at["before"], 3: _at["after"], 4: {P: _at["ammonia"]}, 5: _rest, 6: _purge,
             7: {k: _rest[k] - _purge[k] for k in _rest}})
S.close([1, 7], [2], 1e-9).close([3], [4, 5], 1e-9).close([5], [6, 7], 1e-9)
assert [round(S.total(n), 3) for n in S] == [100, 490, 445, 45, 400, 10, 390]
assert abs(2 * S[1][N] - 2 * S[6][N] - S[4][P]) < 1e-9 and abs(0.8 * S[2][N] - S[3][N]) < 1e-9

X = {"in": 0.3, "mix": 2.9, "react": 5.4, "part": 8.4, "split": 11.0, "out": 13.1}


def joint(c, x, y, colour=GREY, r=0.17):
    """A point where streams meet or part: a branch in a pipe, and no box."""
    c.circle((x, y), r, color=colour, width=1.1, fill=tint(colour, 0.6), layer=MARK)


def block(c, x, y, text="", w=1.7, h=1.1, colour=GREY, k=0.88, line=0.38, width=1.1):
    c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2), (x - w / 2, y + h / 2)], closed=True, color=colour, width=width,
           fill=tint(colour, k))
    if text:
        words(c, x, y, text, line=line)


def loop(c, y, up=1.9, down=1.35, x=None, numbers=(1, 2, 3, 4, 5, 6, 7), text=None, names=True, purge=True, boxes=("react", "part"), w=1.7, h=1.1,
         thin=False, colours=None):
    """The loop with its middle line at the height y. `up` is the way of the recycle over the top, `down` the length of the product stream.
    text gives words to streams: {1: "fresh gas"}; a list is set above its stream. names writes mix and split at the two joints."""
    x = {**X, **(x or {})}
    ink = {1: MASS, 2: MASS, 3: MASS, 4: NH3, 5: MASS, 6: GONE, 7: ROUND, **(colours or {})}
    a, b, r = x["react"], x["part"], 0.17
    width = 0.9 if thin else 1.4
    ways = {1: [(x["in"], y), (x["mix"] - r, y)], 2: [(x["mix"] + r, y), (a - w / 2, y)], 3: [(a + w / 2, y), (b - w / 2, y)],
            4: [(b, y - h / 2), (b, y - h / 2 - down)], 5: [(b + w / 2, y), (x["split"] - r, y)], 6: [(x["split"] + r, y), (x["out"], y)],
            7: [(x["split"], y + r), (x["split"], y + up), (x["mix"], y + up), (x["mix"], y + r)]}
    if not purge:
        del ways[6]
    for n, way in ways.items():
        arrow(c, way, {6: "gone", 7: "round"}.get(n, "mass"), ink[n], width)
    for k, name in ((a, boxes[0]), (b, boxes[1])):
        block(c, k, y, name, w, h)
    joint(c, x["mix"], y)
    joint(c, x["split"], y)
    if names:
        words(c, x["mix"], y - 0.45, "mix")
        words(c, x["split"], y - 0.45, "split" if purge else "turn back")
    mid = {n: ((p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2) for n, p in ways.items()}
    mid[7] = ((x["split"] + x["mix"]) / 2, y + up)
    for n in numbers:
        if n in ways:
            diamond(c, *mid[n], n)
    for n, t in (text or {}).items():
        lines = [t] if isinstance(t, str) else list(t)
        if n == 4:
            words(c, b, y - h / 2 - down - 0.28 - 0.2 * (len(lines) - 1), lines, colour=ink[n])
        else:
            words(c, mid[n][0], mid[n][1] + 0.5 + 0.2 * (len(lines) - 1), lines, colour=ink[n])
    return ways


def pipe(c, points, flow, per_cm, colour=MASS, k=0.55, layer=FILL):
    """A band as wide as its flow. It turns square corners. The points are its middle line."""
    half = flow / per_cm / 2
    c.path([*sides(points, half), *reversed(sides(points, -half))], closed=True, color=colour, width=0.6, fill=tint(colour, k), layer=layer)


def plot(c, box, xs, ys, xticks, yticks, xlabel="", ylabel="", grid=False, tick=str, ytick=str, side=None):
    """The axes of a graph in the box (x0, y0, x1, y1). xs and ys are the ranges. Gives the function from numbers to the page."""
    x0, y0, x1, y1 = box

    def at(u, v):
        return x0 + (x1 - x0) * (u - xs[0]) / (xs[1] - xs[0]), y0 + (y1 - y0) * (v - ys[0]) / (ys[1] - ys[0])

    for v in yticks:
        p = at(xs[0], v)
        if grid:
            c.segment(p, (x1, p[1]), color="light", width=0.6, layer=BACK)
        c.segment((x0 - 0.08, p[1]), (x0, p[1]), width=0.8)
        words(c, x0 - 0.1, p[1], ytick(v), pos="left", gap=1.5)
    for u in xticks:
        p = at(u, ys[0])
        c.segment((p[0], y0 - 0.08), (p[0], y0), width=0.8)
        words(c, p[0], y0 - 0.32, tick(u))
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    if xlabel:
        words(c, (x0 + x1) / 2, y0 - 0.78, xlabel, colour="mutedtext")
    if ylabel:
        words(c, x0 - 0.75 if side is None else side, y1 + 0.58, ylabel, pos="right", gap=0, colour="mutedtext")
    return at


def curve(c, at, f, a, b, n=160, colour="accent", width=2.0, dash="solid"):
    c.path([at(a + (b - a) * k / n, f(a + (b - a) * k / n)) for k in range(n + 1)], color=colour, width=width, dash=dash)


def bottle(c, x, y, w=1.3, h=2.9, level=1.0, colour=WATER, k=0.7, label=None):
    """A bottle with a narrow neck and its lower left corner at (x, y). level 1 is the brim."""
    m, n = x + w / 2, 0.17 * w
    shape = [(m - n, y + h), (m - n, y + 0.84 * h), (x, y + 0.66 * h), (x, y), (x + w, y), (x + w, y + 0.66 * h), (m + n, y + 0.84 * h), (m + n, y + h)]
    if level >= 1:
        c.path(shape, closed=True, color=None, fill=tint(colour, k), layer=BACK)
    elif level > 0:
        c.path([(x, y), (x + w, y), (x + w, y + level * h), (x, y + level * h)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
    c.path(shape, width=1.2)
    if label:
        c.path([(x, y + 0.14 * h), (x + w, y + 0.14 * h), (x + w, y + 0.56 * h), (x, y + 0.56 * h)], closed=True, width=0.7, fill="white")
        words(c, m, y + 0.35 * h, label, line=0.36)


__all__ = ["ARGON", "BACK", "FILL", "GONE", "GREY", "LINE", "MARK", "MASS", "NH3", "ROUND", "S", "WATER", "X", "block", "bottle", "curve", "joint", "loop",
           "pipe", "plot"]
