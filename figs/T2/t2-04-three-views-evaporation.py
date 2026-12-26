"""T2, Chapter 4, fig:mfx-three-views-evaporation. A drop on a leaf, the ways of single molecules that leave the water, and the curve of the vapour."""

from _t2 import BACK, GREY, MAIN, MARK, MOLECULES, WATER, page, tint, words
from _t2_04 import ROOM, drop, graph, math, random, rect

from chb.figlib import FULL, figure

SIDE = 7                                                           # steps from the water to the upper edge of the picture


def ways(rng, n):
    """The ways of n molecules that leave the water at height 0, until they are back or away at SIDE."""
    out = []
    for _ in range(n):
        x, y, run = 0.0, 1.0, [(0.0, 0.0), (0.0, 1.0)]
        while 0 < y < SIDE:
            a = rng.uniform(0, 2 * math.pi)
            x, y = x + math.cos(a), y + math.sin(a)
            run.append((x, y))
        out.append(run)
    return out


RUNS = ways(random.Random(5435), 14)
GONE = [r for r in RUNS if r[-1][1] >= SIDE]
assert len(GONE) == 2


@figure("t2-04-three-views-evaporation", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. What you see: a drop on a leaf. What the molecules do: many short ways that begin at the water and end "
            "in it again, and two that get away through the top. What the curve says: the vapour falls steeply near the drop and "
            "slowly farther out.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.2, "what you see"), (6.75, "what the molecules do"), (11.2, "what the curve says")):
        words(c, x, 7.0, name)
    green = "#3F7D3A"
    c.path([(0.4, 2.2), (1.2, 2.45), (2.4, 2.4), (3.6, 2.6), (4.1, 3.1), (3.3, 2.1), (2.2, 1.75), (1.1, 1.8)], closed=True, color=green, width=1.0, fill=tint(green, 0.35), layer=BACK)
    drop(c, 2.2, 3.52, 1.1)
    words(c, 2.2, 0.75, "a drop, and no change")
    # the molecules
    s = 4.0 / SIDE
    rect(c, 4.75, 1.3, 8.75, 1.95, colour=None, fill=WATER, k=0.6, width=0, layer=BACK)
    c.segment((4.75, 1.95), (8.75, 1.95), color=WATER, width=1.2)
    rng = random.Random(6)
    for i, run in enumerate(RUNS):
        away = run in GONE
        left, right = min(p[0] for p in run) * s, max(p[0] for p in run) * s
        x0 = 4.85 - left + (3.8 - (right - left)) * ((i * 0.618 + 0.25) % 1)
        colour = MOLECULES if away else tint(GREY, 0.35)
        pts = [(x0 + s * x, 1.95 + s * min(max(y, 0), SIDE)) for x, y in run]
        c.path(pts, color=colour, width=1.5 if away else 0.7, arrow="->" if away else None, layer=MARK if away else MAIN)
    for _ in range(60):
        c.circle((rng.uniform(4.85, 8.65), rng.uniform(1.37, 1.86)), 0.05, fill=WATER, color=WATER, width=0.3)
    words(c, 6.75, 0.75, f"{len(RUNS)} leave, {len(GONE)} get away, simulated")
    g = graph(c, (10.0, 1.3, 12.8, 5.8), (1, 6), (0, 1), [1, 2, 4, 6], [0, 0.5, 1], "distance in radii", "vapour", low=0.78)
    c.path([g(1 + 5 * k / 100, 0.5 + 0.5 / (1 + 5 * k / 100)) for k in range(101)], color=MOLECULES, width=1.8)
    c.segment(g(1, 0.5), g(6, 0.5), color=ROOM, width=0.9, dash="dashed")
    words(c, *g(3.6, 0.4), "the room", colour=ROOM)
