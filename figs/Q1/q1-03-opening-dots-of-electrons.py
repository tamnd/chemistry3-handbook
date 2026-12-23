"""Q1, Chapter 3, fig:ope-opening-dots-of-electrons. Four screens with 10, 200, 3000 and 50 000 dots, drawn by lot behind two slits. Not photographs."""

from _q1_03 import FILL, FULL, INK, blend, cells, draws, math, page, random, text

from chb.figlib import figure

COLOURS = "real"
H = 1.95
NUMBERS = (10, 200, 3000, 50000)
STRIPES, WIDE_AS = 6.0, 0.36                                    # stripes across a screen, and the width of their common hill
NIGHT, GLOW = "#0B1020", "#EAF2FF"
W, TALL, PIXEL = 3.12, 3.72, 0.04


def pattern(x):
    """The square of the wave behind two slits at the place x, from -0.5 to 0.5 of the screen."""
    return math.cos(math.pi * STRIPES * x) ** 2 * math.exp(-((x / WIDE_AS) ** 2))


@figure("q1-03-opening-dots-of-electrons", size=(FULL, H), kind="graph",
        alt="Four dark screens with bright dots. With 10 dots there is no order. With 200 dots one can guess at stripes. With 3000 dots there are upright stripes. With 50 000 dots the stripes are bright bands with "
            "dark bands between them.")
def dots(c):
    page(c, FULL, H)
    later = []                                                  # the small squares, set when all labels stand
    for i, n in enumerate(NUMBERS):
        x0, y0 = 0.08 + 3.38 * i, 0.95
        c.path([(x0, y0), (x0 + W, y0), (x0 + W, y0 + TALL), (x0, y0 + TALL)], closed=True, color=None, fill=NIGHT, layer=FILL)
        rng = random.Random(40 + i)
        spots = [(x + 0.5, rng.random()) for x in draws(pattern, n, 1900 + i, -0.5, 0.5, 1.0)]
        assert len(spots) == n
        if n <= 3000:
            r = {10: 0.09, 200: 0.055, 3000: 0.028}[n]
            for x, y in spots if n < 3000 else ():
                c.circle((x0 + r + (W - 2 * r) * x, y0 + r + (TALL - 2 * r) * y), r / 2 + 0.01, n=12, color=None, fill=GLOW)
            if n == 3000:
                later.append(([(x0 + (W - r) * x, y0 + (TALL - r) * y) for x, y in spots], GLOW, r))
        else:                                                   # so many that the dots cover each other: count them in small squares
            nx, ny = round(W / PIXEL), round(TALL / PIXEL)
            hits = {}
            for x, y in spots:
                key = int(x * nx), int(y * ny)
                hits[key] = hits.get(key, 0) + 1
            top = 18
            for k in range(1, 7):
                now = [(x0 + a * PIXEL, y0 + b * PIXEL) for (a, b), m in hits.items() if min(6, 1 + 6 * m // top) == k]
                later.append((now, blend(NIGHT, GLOW, k / 6), PIXEL))
        text(c, x0 + W / 2, 0.45, f"{n:,} dots".replace(",", " ") if n >= 10000 else f"{n} dots", INK)
    for spots, colour, unit in later:
        cells(c, spots, colour, unit)
