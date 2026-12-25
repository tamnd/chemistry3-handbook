"""M1, Chapter 12, fig:rop-starter. Four starters share forty rings of lactide."""

from _m1_12 import FULL, GREY, MARK, ONE, TWO, W, chain, figure, math, page, panel, ringlet, spots, words


def starter(c, p, r=0.13):
    x, y = p
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill=TWO, color=TWO, width=1.0, layer=MARK)


@figure("m1-12-starter-sets-the-length", size=(FULL, 1.75), kind="apparatus",
        alt="Left, a box with four squares and forty small rings. Right, four chains, each with a square at one end and twenty beads in ten pairs.")
def f(c):
    page(c, FULL, 1.75)
    panel(c, 0.05, 0.75, 5.4, 4.35, k=0.96)
    ends = [(0.9, 1.4), (4.5, 1.5), (1.4, 3.7), (4.0, 3.5)]
    for p in ends:
        starter(c, p)
    rings = spots(40, (0.35, 1.0, 5.1, 4.1), 5, 0.42, ends)
    assert len(rings) == 40
    for p in rings:
        ringlet(c, p, 0.13)
    c.arrow((5.65, 2.55), (6.55, 2.55), color="ink", width=1.4)
    panel(c, 6.8, 0.75, W - 0.05, 4.35, k=0.96)
    for k in range(4):
        y = 1.25 + 0.87 * k
        places = [(7.45 + 0.27 * n + 0.07 * (n // 2), y + 0.16 * math.sin(0.55 * n + 1.3 * k)) for n in range(20)]
        c.path([(7.15, places[0][1]), places[0]], color="ink", width=1.0)
        chain(c, places, r=0.1)
        starter(c, (7.12, places[0][1]))
    words(c, 2.7, 0.35, "4 starters and 40 rings", GREY)
    words(c, (6.8 + W) / 2, 0.35, "4 chains of 10 rings, or 20 units", GREY)
    assert ONE
