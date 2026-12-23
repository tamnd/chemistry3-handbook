"""P3, Chapter 9, fig:ice-small-start. Three cubes of molecules with their borders in colour, and the account of gain and cost for each size."""

import math

from _p3_09 import HEAT, ICE, WORK, curve, dot, draw, graph, page, tint, words

from chb.figlib import FULL, figure

GAIN, COST = 0.213, 1.0


def border(m): return m ** 3 - (m - 2) ** 3
def account(m): return COST * border(m) - GAIN * m ** 3


@figure("p3-09-small-start-costs", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Left: cubes with 3, 10 and 27 molecules along an edge, cut to show the coloured border. In the smallest nearly all molecules are at the border. Right: the sum of cost and gain climbs to a hill at 18 molecules along the edge and falls from there, and it is below zero at 27.")
def start(c):
    page(c, FULL, 3.3)
    best = max(range(3, 40), key=account)
    assert best == 18 and round(account(18)) == 494 and account(26) > 0 > account(27), (best, account(best), account(26), account(27))
    x = 0.25
    for m, size, share in ((3, 0.62, 96), (10, 1.45, 49), (27, 2.5, 21)):
        assert round(100 * border(m) / m ** 3) == share, border(m) / m ** 3
        u = size / m
        for i in range(m):
            for j in range(m):
                edge = i in (0, m - 1) or j in (0, m - 1)
                c.circle((x + (i + 0.5) * u, 3.4 + (j + 0.5) * u), 0.46 * u, n=16 if m < 20 else 8, fill=HEAT if edge else tint(ICE, 0.6), color=None)
        words(c, x + size / 2, 2.95, str(m), size="small")
        words(c, x + size / 2, 2.42, f"{share} \\%", HEAT, size="small")
        x += size + 0.42
    words(c, 2.8, 1.75, "molecules along the edge", "mutedtext", size="small")
    words(c, 2.8, 1.25, "share at the border", HEAT, size="small")
    words(c, 2.8, 7.2, "cut through the middle", "mutedtext", size="small")
    f = graph(c, (0, 32), (-1100, 700), (7.3, 1.15, 13.1, 7.35), (0, 10, 20, 30), (-1000, -500, 0, 500), "molecules along the edge", "cost less gain, kJ/mol times molecules", left=1.35, up=0.5)
    draw(c, f, [(0, 0), (32, 0)], "ink", 1.0)
    pts = [(m, account(m)) for m, _ in curve(lambda q: 0, 2, 32, 200)]
    draw(c, f, [q for q in pts if q[1] > -1100], WORK, 2.4)
    dot(c, f(18, 494), WORK, 0.1)
    dot(c, f(27, account(27)), WORK, 0.1)
    words(c, *f(18, 610), "the top: 18", WORK, size="small")
    words(c, *f(26, -330), "below zero", WORK, pos="left", size="small")
    words(c, *f(26, -540), "from 27 on", WORK, pos="left", size="small")
    assert math.isfinite(account(2))
