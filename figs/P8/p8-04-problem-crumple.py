from _p8_04 import ATTRACT, BACK, EDGE, FULL, GREY, MAIN, OIL, OILEDGE, REPEL, figure, math, page, pool, quad, soap, tint, words

COLOURS = "real"


@figure("p8-04-problem-crumple", size=(FULL, 2.05), kind="particles",
        alt="Three troughs from the side. In the first a full layer of 14 molecules stands on the water, held by a wall at 33 millinewtons per "
            "metre. In the second the wall pushes with 40, and the same 14 stand closer. In the third a drop of oil lies in the middle of the "
            "layer, the wall has moved in, and the pressure is 33 again.")
def crumple(c):
    page(c, FULL, 2.05)
    y = 1.9
    for k, (name, wide, push) in enumerate((("full", 3.35, "33 mN/m"), ("pressed", 3.0, "40 mN/m"), ("a drop has formed", 2.75, "33 mN/m"))):
        x = 0.25 + 4.47 * k
        pool(c, x, 0.9, x + 4.1, y)
        n = 14
        for i in range(n):
            q = x + 0.12 + (wide - 0.24) * i / (n - 1)
            if k == 2 and 4 <= i <= 9:
                continue
            soap(c, (q, y - 0.03), 90, 0, 0.8, 0.1, corners=8)
        if k == 2:
            m = x + wide / 2
            c.path([(m + 0.72 * math.cos(math.radians(a)), y + (0.62 if a < 180 else 0.25) * math.sin(math.radians(a))) for a in range(0, 360, 6)], closed=True,
                   color=OILEDGE, width=1.2, fill=tint(OIL, 0.4), layer=MAIN)
            words(c, m, y + 0.2, "drop")
        quad(c, x + wide + 0.02, y - 0.25, x + wide + 0.17, y + 1.0, REPEL, 0, BACK)
        c.arrow((x + wide + 0.85, y + 0.55), (x + wide + 0.22, y + 0.55), color=ATTRACT, width=3.0 if k == 1 else 2.0)
        words(c, x + 2.05, 4.65, name)
        words(c, x + 2.05, 4.15, push, colour=ATTRACT)
        words(c, x + 2.05, 1.35, "water", colour=EDGE)
    words(c, 6.75, 0.45, "the wall holds the layer from the right", colour=GREY)
