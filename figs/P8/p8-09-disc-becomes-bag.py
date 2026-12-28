"""P8, Chapter 9: disc, dish, cup and bag, cut in the middle."""

from _p8_09 import EDGE, FULL, HEAD, REPEL, bend_of, figure, math, page, polar, pool, ring, soap, words

TALL, SIZE = 0.31, 0.075                     # length of a tail and radius of a head, cm


def bowl(c, p, r, half, n, tall=TALL, size=SIZE):
    """A bent sheet with the middle line on a circle of the radius r round p, from -half to half degrees about the lowest place."""
    q = tall + 0.9 * size + 0.02
    for s, m in ((1, round(n * (r + q) / r)), (-1, round(n * (r - q) / r))):
        for k in range(m):
            a = 270 - half + 2 * half * (k + 0.5) / m
            b = a + 180 if s > 0 else a
            edge = k in (0, m - 1)
            soap(c, polar(p, a, r + s * q), b, -1, tall, size, bend=bend_of(k, 16), width=0.8, ink=REPEL if edge else HEAD)


@figure("p8-09-disc-becomes-bag", size=(FULL, 2.3), kind="drawing",
        alt="Four cuts through a sheet of two layers of molecules. First it is flat, with the tails open to the water at both ends. Then it bends to a "
            "dish, and then to a cup with a narrow mouth. Last it is a closed ring with water inside and without an end.")
def bag(c):
    page(c, FULL, 2.3)
    pool(c, 0.1, 0.1, 13.36, 5.74, skin=False, light=0.88)
    w, flat = 3.3, 1e3
    bowl(c, (1.95, 3.0 + flat), flat, math.degrees(w / 2 / flat), 19)
    cap = w / 2 / math.radians(62)
    bowl(c, (5.5, 2.2 + cap), cap, 62, 19)
    bowl(c, (8.8, 3.0), 1.05, 132, 27)
    ring(c, (11.87, 3.0), 1.4, 54, tall=TALL, size=SIZE)
    for x, t in ((1.95, "disc"), (5.5, "dish"), (8.8, "cup"), (11.87, "bag")):
        words(c, x, 5.3, t)
    for x in (3.7, 7.15, 10.25):
        c.path([(x - 0.12, 5.3), (x + 0.25, 5.3)], arrow="->", width=1.2)
    words(c, 11.87, 3.0, "water", colour=EDGE)
    words(c, 1.95, 1.2, ["orange: the edge,", "where tails see water"], colour=REPEL)
    words(c, 8.8, 3.1, "water", colour=EDGE)
