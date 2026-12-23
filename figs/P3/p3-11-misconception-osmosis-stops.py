"""P3, Chapter 11, fig:osm-traffic. The traffic of water through a wall at the start and at the end."""

from _p3_11 import POOL, SWEET, WATER, arrowhead, page, places, rect, sieve, sugar, water, words

from chb.figlib import FULL, figure


@figure("p3-11-misconception-osmosis-stops", size=(FULL, 2.7), aspect="auto", kind="particles",
        alt="Two frames with a wall in the middle, water on the left and sugar water on the right. At the start five arrows go to the right and three to the left. At the end four go to the right and four to the left.")
def traffic(c):
    page(c, FULL, 2.7)
    for k, (name, right, left, say) in enumerate((("start", 5, 3, "more go to the right"), ("end", 4, 4, "as many to the left as to the right"))):
        x0, x1, y0, y1 = 0.2 + 6.75 * k, 6.5 + 6.75 * k, 1.0, 6.1
        m = (x0 + x1) / 2
        rect(c, x0, y0, m, y1, POOL, None)
        rect(c, m, y0, x1, y1, SWEET, None)
        rect(c, x0, y0, x1, y1, None, "muted", 0.8)
        sieve(c, m, y0, y1, 9)
        step = (y1 - y0) / 9
        order = [1, -1, 1, -1, 1, -1, 1, -1] if k else [1, 1, -1, 1, -1, 1, -1, 1]
        assert order.count(1) == right and order.count(-1) == left
        for j, d in enumerate(order):
            y = y0 + step * (j + 1)
            arrowhead(c, (m - 0.75 * d, y), (m + 0.75 * d, y), WATER, 1.7)
        for i, (u, v) in enumerate(places(11 if k else 13, (x0 + 0.3, y0 + 0.3, m - 1.05, y1 - 0.3), 0.55, seed=61 + k)):
            water(c, u, v, 0.12, 40 * i)
        spots = places(15 if k else 13, (m + 1.05, y0 + 0.35, x1 - 0.35, y1 - 0.35), 0.55, seed=71 + k)
        for i, (u, v) in enumerate(spots):
            if i % 3 == 0:
                sugar(c, u, v, 0.15, 35 * i)
            else:
                water(c, u, v, 0.12, 40 * i)
        words(c, m, 6.5, name, size="normalsize")
        words(c, m, 0.5, say)
