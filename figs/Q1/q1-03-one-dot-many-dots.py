"""Q1, Chapter 3, fig:ope-one-dot-many-dots. Level 2 of a box looked at once, 100 times and 10 000 times, with the square of its function."""

from _q1_03 import INK, SQUARE, W95, blend, cells, cloud, dot, draws, hard, page, random, square, text

from chb.figlib import figure

H = 2.05
PIXEL, DEEP = 0.05, 1.25


@figure("q1-03-one-dot-many-dots", size=(W95, H), kind="graph",
        alt="Three pictures of one box, each with the same curve of two equal hills. Under the first curve lies one dot. Under the second lie a hundred dots, more of them under the hills. Under the third lie ten thousand "
            "dots, which make two dense clouds with an empty gap in the middle.")
def one_and_many(c):
    page(c, W95, H)
    later = []
    for i, (n, words) in enumerate(((1, "1 box"), (100, "100 boxes"), (10000, "10 000 boxes"))):
        x0 = 0.3 + 4.3 * i
        x1, low = x0 + 3.6, 0.75
        base = low + DEEP + 0.15
        hard(c, x0, x1, base, 4.55)
        cloud(c, square(2), x0, x1, base, 0.98)
        rng = random.Random(3 + i)
        spots = [(x, rng.random()) for x in draws(square(2), n, 31 + i)]
        if n < 1000:
            for x, y in spots:
                dot(c, x0 + 3.6 * x, low + DEEP * y, 0.09 if n == 1 else 0.042)
        else:
            nx, ny = round(3.6 / PIXEL), round(DEEP / PIXEL)
            hits = {}
            for x, y in spots:
                key = int(x * nx), int(y * ny)
                hits[key] = hits.get(key, 0) + 1
            for k in range(1, 6):
                later.append(([(x0 + a * PIXEL, low + b * PIXEL) for (a, b), m in hits.items() if min(5, 1 + m // 3) == k], blend("#FFFFFF", SQUARE, 0.12 + 0.88 * k / 5), PIXEL))
        text(c, (x0 + x1) / 2, 0.35, words, INK)
    for spots, colour, unit in later:
        cells(c, spots, colour, unit)
