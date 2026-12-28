"""E3, Chapter 4, fig:egg-kneading. Four states of one dough: mixed, a few minutes later, kneaded, kneaded far too long."""

from _e3_04 import FILL, FULL, GREY, PROTEIN, card, figure, lines, math, page, random, spline, wave, way

GRAIN = "#F5E3C4"


@figure("e3-04-kneading", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="Four pictures with pale round grains of starch and red protein. Mixed: separate red lumps. A few minutes later: the lumps "
            "touch and form short strings. Kneaded: long red threads lie side by side with the grains between them. Kneaded too "
            "long: the threads are torn to short pieces.")
def knead(c):
    page(c, FULL, 2.6)
    for k, name in enumerate((("mixed",), ("a few minutes", "later"), ("kneaded",), ("kneaded", "far too long"))):
        x = 0.12 + 3.4 * k
        card(c, x, 1.35, x + 3.0, 6.4, color=GREY)
        lines(c, x + 1.5, 0.95, name, pos="center")
        if k:
            way(c, (x - 0.38, 3.9), (x - 0.02, 3.9))
        rng = random.Random(3)
        if k < 2:
            grains = [(0.5 + 1.0 * i + rng.uniform(-0.1, 0.1), 1.9 + 0.98 * j + rng.uniform(-0.1, 0.1)) for j in range(5) for i in range(3)]
        else:
            grains = [(0.42 + 0.72 * i + (0.18 if j % 2 else 0), 1.86 + 1.02 * j) for j in range(5) for i in range(4) if not (j % 2 and i == 3)]
        for i, (u, v) in enumerate(grains):
            c.circle((x + u, v), 0.24 if i % 2 else 0.19, color="#B45309", fill=GRAIN, width=0.7)
        if k == 0:
            for u, v in ((1.0, 2.4), (2.0, 2.9), (0.95, 3.6), (2.05, 4.4), (1.0, 4.95), (2.05, 5.75), (0.95, 5.95)):
                blob(c, x + u, v)
        if k == 1:
            for p, q in (((1.0, 2.4), (2.0, 2.9)), ((2.0, 2.9), (0.95, 3.6)), ((0.95, 3.6), (1.0, 4.95)), ((1.0, 4.95), (2.05, 4.4)), ((1.0, 4.95), (2.05, 5.75))):
                c.path(wave((x + p[0], p[1]), (x + q[0], q[1]), 0.07, 1.5, p[0], 30), color=PROTEIN, width=3.4)
            for u, v in ((1.0, 2.4), (2.0, 2.9), (0.95, 3.6), (2.05, 4.4), (1.0, 4.95), (2.05, 5.75)):
                blob(c, x + u, v, 0.8)
        if k >= 2:
            for j in range(4):
                for d in (-0.16, 0, 0.16):
                    y = 2.37 + 1.02 * j + d
                    if k == 2:
                        c.path(wave((x + 0.12, y), (x + 2.88, y), 0.06, 2.4, j, 60), color=PROTEIN, width=1.8)
                    else:
                        for a in range(3):
                            u = 0.22 + 0.95 * a + 0.13 * math.sin(9 * j + 25 * d + a)
                            c.path(wave((x + u, y + 0.1 * math.sin(5 * a + 31 * d)), (x + u + 0.5, y + 0.1 * math.sin(7 * a + 17 * d + j)), 0.05, 1.0, a + j, 20), color=PROTEIN, width=1.8)


def blob(c, x, y, size=1.0):
    r = 0.24 * size
    c.path(spline([(x + r * (1 + 0.25 * math.sin(3 * a + x)) * math.cos(a), y + r * (1 + 0.25 * math.sin(3 * a + x)) * math.sin(a)) for a in [2 * math.pi * k / 10 for k in range(11)]], 5), closed=True, color=PROTEIN, fill=FILL["protein"], width=1.4)
