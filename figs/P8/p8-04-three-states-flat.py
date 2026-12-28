from _p8_04 import EDGE, FULL, WATER, figure, math, page, quad, random, seen, spread, words

COLOURS = "real"
W, D = 4.0, 0.36


@figure("p8-04-three-states-flat", size=(FULL, 2.15), kind="particles",
        alt="Three squares of water from above. Left, one round island of circles that lie close together, and four single circles far "
            "from it. Middle, circles that fill the square in disorder, with small gaps. Right, circles in straight rows that fill the "
            "square.")
def states(c):
    page(c, FULL, 2.15)
    y, r = 0.85, 0.46 * D
    for k, name in enumerate(("gas with an island", "flat liquid", "flat solid")):
        x = 0.2 + 4.53 * k
        quad(c, x, y, x + W, y + W, WATER, 0.82, edge=EDGE)
        words(c, x + W / 2, 0.4, name)
        rows = [(x + 0.23 + D * (i + 0.5 * (j % 2)), y + 0.25 + D * math.sqrt(3) / 2 * j) for j in range(12) for i in range(11)
                if 0.23 + D * (i + 0.5 * (j % 2)) < W - 0.15]
        if k == 0:
            m = (x + 1.55, y + 2.35)
            for p in rows:
                if math.dist(p, m) < 1.05:
                    seen(c, p, r)
            for q in ((3.3, 3.5), (3.5, 1.5), (2.3, 0.45), (0.5, 0.5)):
                seen(c, (x + q[0], y + q[1]), r)
        elif k == 1:
            rnd = random.Random(8)
            pts = spread(82, x + 0.2, y + 0.2, x + W - 0.2, y + W - 0.2, 0.345, 8, 60000)
            for p in pts:
                seen(c, (p[0] + rnd.uniform(-0.005, 0.005), p[1]), r)
        else:
            for p in rows:
                seen(c, p, r)
