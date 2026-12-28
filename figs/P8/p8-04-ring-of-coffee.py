from _p8_04 import BACK, COAT, EDGE, FULL, GREY, MARK, WATER, WOOD, body, figure, math, page, quad, random, spread, tint, words

COLOURS = "real"


@figure("p8-04-ring-of-coffee", size=(FULL, 2.75), kind="story",
        alt="Three moments of a drop of coffee on a table, cut from the side and seen from above. First a high drop with grains spread in it. "
            "Then a flat drop of the same width: arrows inside run to the rim, and many grains are there. Last the drop is dry, and a brown "
            "ring of grains lies where the rim was.")
def ring(c):
    page(c, FULL, 2.75)
    rnd = random.Random(4)
    w, y, r = 1.75, 4.3, 1.4
    for k, (h, name) in enumerate(((1.2, "wet"), (0.5, "half dry"), (0.0, "dry"))):
        x = 2.3 + 4.43 * k
        quad(c, x - 2.05, y - 0.28, x + 2.05, y, WOOD, 0.55)

        def top(q, h=h):
            return y + h * (1 - (q / w) ** 2)

        if h:
            body(c, [(x + w * (i / 30 - 1), top(w * (i / 30 - 1))) for i in range(61)])
            for q in (-1.5, -0.75, 0, 0.75, 1.5) if k == 0 else (-1.6, -1.25, 1.25, 1.6):
                c.arrow((x + q, top(q) + 0.14), (x + q * 1.08, top(q) + 0.62), color=GREY, width=0.9)
            c.circle((x, 1.75), r, color=EDGE, width=1.2, fill=tint(WATER, 0.75), layer=BACK)
        else:
            c.circle((x, 1.75), r, color=GREY, width=0.6, layer=BACK)
        if k == 1:
            for s in (-1, 1):
                c.arrow((x + s * 0.25, y + 0.17), (x + s * 1.15, y + 0.17), color=EDGE, width=1.6)
            for i in range(8):
                a = math.radians(45 * i + 22)
                c.arrow((x + 0.3 * math.cos(a), 1.75 + 0.3 * math.sin(a)), (x + 0.95 * math.cos(a), 1.75 + 0.95 * math.sin(a)), color=EDGE, width=1.2)
        rim = (0, 60, 110)[k]
        for i in range(rim):
            a, b = 2 * math.pi * i / rim + rnd.uniform(-0.02, 0.02), r - rnd.uniform(0.05, 0.2)
            c.circle((x + b * math.cos(a), 1.75 + b * math.sin(a)), 0.055, fill=COAT, color=None, layer=MARK)
        for p in spread((110, 50, 0)[k], x - r, 1.75 - r, x + r, 1.75 + r, 0.12, 3 + k, 90000) if k < 2 else ():
            if math.dist(p, (x, 1.75)) < r - 0.1:
                c.circle(p, 0.055, fill=COAT, color=None, layer=MARK)
        n = (26, 9, 0)[k]
        for i in range(n):
            q = w * 0.88 * (2 * (i + 0.5) / n - 1)
            c.circle((x + q, y + 0.07 + rnd.uniform(0, 1) * max(0.0, top(q) - y - 0.16)), 0.055, fill=COAT, color=None, layer=MARK)
        for i in range((0, 5, 11)[k]):
            for s in (-1, 1):
                c.circle((x + s * (w - 0.1 - 0.085 * (i % 4)), y + 0.06 + 0.1 * (i // 4)), 0.055, fill=COAT, color=None, layer=MARK)
        words(c, x, 6.65, name)
    words(c, 0.45, 3.65, "from above:", pos="right", colour=GREY)
