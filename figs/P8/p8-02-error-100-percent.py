import random

from _p8 import ATTRACT, EDGE, GRAIN, GREY, STRUT, WATER, page, tint

from chb.figlib import BACK, FILL, FULL, MARK, figure

COLOURS = "real"


@figure("p8-02-error-100-percent", size=(FULL, 2.5), kind="drawing",
        alt="Three closed boxes with the same dots of vapour, a little above 100 percent. The first has a pond, and an arrow goes down "
            "to it: the pond grows. The second has five grains, each with a coat of water: drops grow. The third has only vapour: nothing "
            "happens.")
def hundred(c):
    page(c, FULL, 2.5)
    w, y0, h = 3.7, 1.55, 3.4
    for n, (words, what) in enumerate((("a pond", "the pond grows"), ("grains of dust", "each grain gets a drop"), ("clean air", "nothing happens"))):
        x = 0.5 + 4.35 * n
        c.rounded_rect(x, y0, x + w, y0 + h, 0.05, color="ink", width=1.4)
        grains = [(x + a, y0 + b) for a, b in ((0.7, 0.9), (1.9, 1.7), (3.0, 0.8), (0.9, 2.6), (2.9, 2.7))] if n == 1 else []
        rnd = random.Random(20 + n)
        k = 0
        while k < 34:
            p = (rnd.uniform(x + 0.12, x + w - 0.12), rnd.uniform(y0 + (1.0 if n == 0 else 0.12), y0 + h - 0.12))
            if all((p[0] - g[0]) ** 2 + (p[1] - g[1]) ** 2 > 0.2 for g in grains):
                c.circle(p, 0.05, color=None, fill=tint(WATER, 0.25), layer=FILL)
                k += 1
        for g in grains:
            c.circle(g, 0.34, color=EDGE, width=1.0, fill=tint(WATER, 0.6), layer=FILL)
            c.circle(g, 0.12, color=GREY, width=0.8, fill=tint(GRAIN, 0.2), layer=MARK)
        if n == 0:
            c.polygon([(x + 0.02, y0 + 0.02), (x + w - 0.02, y0 + 0.02), (x + w - 0.02, y0 + 0.85), (x + 0.02, y0 + 0.85)], color=None, fill=tint(WATER, 0.6), layer=BACK)
            c.segment((x, y0 + 0.85), (x + w, y0 + 0.85), color=EDGE, width=1.6)
            for d in (0.9, 1.85, 2.8):
                c.arrow((x + d, y0 + 1.6), (x + d, y0 + 0.95), color=ATTRACT, width=1.6, layer=MARK)
        c.text((x + w / 2, 5.4), STRUT + words)
        c.text((x + w / 2, 1.0), STRUT + what, color=EDGE)
    c.text((6.7, 0.4), STRUT + "a little above 100 percent in all three", color=GREY)
