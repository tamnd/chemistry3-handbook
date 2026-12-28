from _p8_04 import ATTRACT, BACK, EDGE, FULL, GREY, MAIN, OIL, OILEDGE, REPEL, WATER, figure, math, page, quad, tint, words

COLOURS = "real"


@figure("p8-04-problem-puddle-rainbow", size=(FULL, 2.5), kind="drawing",
        alt="Left, a film of oil on water, cut from the side. It is thickest in the middle and thin at both ends, and a small square marks one "
            "place. Right, this place much larger. Light falls on the oil, one part comes back from the outer face of the oil, and another "
            "part goes through and comes back from the water. The oil has the index 1.47 and the water 1.33.")
def puddle(c):
    page(c, FULL, 2.5)
    x0, x1, y = 0.2, 6.2, 2.2
    quad(c, x0, 0.9, x1, y, WATER, 0.75)
    quad(c, x0, 0.3, x1, 0.9, GREY, 0.55)
    words(c, 3.2, 0.6, "road")
    words(c, 3.2, 1.5, "water", colour=EDGE)
    m, w = 3.2, 2.85
    c.path([(m + w * (i / 30 - 1), y + 0.95 * math.cos(math.pi * (i / 30 - 1) / 2) ** 1.6 if 0 < i < 60 else y) for i in range(61)], closed=True, color=OILEDGE,
           width=1.2, fill=tint(OIL, 0.45), layer=MAIN)
    c.segment((x0, y), (x1, y), color=EDGE, width=1.2)
    words(c, m, y + 0.42, "oil")
    words(c, m, 3.75, "thickest in the middle", colour=GREY)
    a = 4.55
    c.path([(a - 0.22, y - 0.2), (a + 0.22, y - 0.2), (a + 0.22, y + 0.8), (a - 0.22, y + 0.8)], closed=True, width=1.0, layer=MAIN)
    c.segment((a + 0.22, y + 0.8), (7.4, 3.1), color=GREY, width=0.6, dash="dashed")
    c.segment((a + 0.22, y - 0.2), (7.4, 1.6), color=GREY, width=0.6, dash="dashed")
    g, h = 1.6, 1.5
    quad(c, 7.4, 0.3, 13.26, g, WATER, 0.75)
    c.path([(7.4, g), (13.26, g), (13.26, g + h), (7.4, g + h)], closed=True, color=None, fill=tint(OIL, 0.6), layer=BACK)
    c.segment((7.4, g), (13.26, g), color=EDGE, width=1.2)
    c.segment((7.4, g + h), (13.26, g + h), color=OILEDGE, width=1.2)
    words(c, 7.55, 0.95, "water, $n = 1.33$", pos="right", colour=EDGE)
    words(c, 7.55, g + 0.45, "oil, $n = 1.47$", pos="right")
    words(c, 7.55, g + h + 0.35, "air", pos="right")
    p = (9.9, g + h)
    k = (p[0] + 0.36 * h, g)
    q = (k[0] + 0.36 * h, g + h)
    up = 2.55
    c.arrow((p[0] - 0.58 * up, p[1] + up), p, width=2.0)
    c.arrow(p, (p[0] + 0.58 * up, p[1] + up), color=ATTRACT, width=1.8)
    c.path([p, k, q], color=REPEL, width=1.8)
    c.arrow(q, (q[0] + 0.58 * up, q[1] + up), color=REPEL, width=1.8)
    words(c, p[0] + 0.58 * up - 0.1, p[1] + up + 0.27, "1", colour=ATTRACT)
    words(c, q[0] + 0.58 * up + 0.1, q[1] + up + 0.27, "2", colour=REPEL)
    words(c, p[0] - 0.58 * up - 0.15, p[1] + up - 0.2, "light", pos="left")
