"""E3, Chapter 7, fig:oil-one-start. One radical and a long row of hydroperoxides. Drawn as an idea."""

from _e3_07 import FULL, OXY, RAD, bent, chain, figure, lines, page, spin, tint, words


@figure("e3-07-one-start-many-products", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="One red radical at the left goes along a winding way through three rows of eight chains. Each chain on the way has a "
            "red OOH mark. At the end two radicals meet and the way stops.")
def one_start(c):
    page(c, FULL, 2.5)
    xs = [2.5 + 1.22 * k for k in range(8)]
    ys = (5.0, 3.35, 1.7)
    way = []
    for k, y in enumerate(ys):
        way += [(x, y) for x in (xs if k % 2 == 0 else xs[::-1])]
    assert len(way) == 24
    spin(c, 0.9, ys[0], 0.14)
    words(c, 0.95, 5.55, "one start")
    c.arrow((1.12, ys[0]), (xs[0] - 0.42, ys[0]), color=RAD, width=1.2)
    for k, (x, y) in enumerate(way):
        chain(c, x - 0.36, y - 0.32, n=7, step=0.12, width=1.6)
        c.circle((x, y + 0.1), 0.13, fill=tint(OXY, 0.35), color=OXY, width=1.0)
        if k + 1 < len(way):
            p, q = way[k + 1]
            if q == y:
                s = 1 if p > x else -1
                c.arrow((x + 0.25 * s, y + 0.1), (p - 0.25 * s, q + 0.1), color=RAD, width=0.9)
            else:
                s = 1 if x > 6 else -1
                bent(c, (x + 0.2 * s, y + 0.05), (p + 0.2 * s, q + 0.2), 0.45 * s, RAD, 0.9)
    x, y = way[-1]
    c.arrow((x + 0.25, y + 0.1), (x + 0.85, y + 0.1), color=RAD, width=1.2)
    spin(c, x + 1.08, y + 0.1, 0.14)
    spin(c, x + 1.4, y + 0.1, 0.14)
    lines(c, x + 1.25, y - 0.65, ("two meet:", "the end"))
    c.circle((0.7, 0.55), 0.13, fill=tint(OXY, 0.35), color=OXY, width=1.0)
    words(c, 1.0, 0.55, "a new hydroperoxide on a chain", pos="right")
    words(c, 13.3, 0.35, "24 of about 1000 are drawn", pos="left", color="mutedtext")
