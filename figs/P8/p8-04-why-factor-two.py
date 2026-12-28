from _p8_04 import EDGE, FULL, GREY, MARK, figure, page, pool, soap, sodium, spread, surface, tint, words

COLOURS = "real"


@figure("p8-04-why-factor-two", size=(0.95 * FULL, 2.55), kind="particles",
        alt="Two pieces of the surface of water from the side. Left, seven soap ions with a minus at the top and seven sodium ions close "
            "below them, one single soap ion and one sodium ion inside, factor two. Right, the same seven soap ions at the top, and the "
            "water is full of sodium and chloride ions, factor one.")
def factor(c):
    page(c, 0.95 * FULL, 2.55)
    y, w = 4.55, 5.8
    for x, name, m in ((0.2, "pure water", r"$m = 2$"), (6.75, "much table salt", r"$m = 1$")):
        pool(c, x, 1.0, x + w, y)
        heads = surface(c, x + 0.1, x + w - 0.1, y, 7, -1, 0.95, 0.17, bend=20)
        words(c, x + w / 2 - 0.6, 0.55, name + ":")
        words(c, x + w / 2 + 1.35, 0.55, m)
        for k, p in enumerate(heads):
            sodium(c, (p[0] + (0.14 if k % 2 else -0.12), p[1] - 0.42), 0.12)
        soap(c, (x + 1.5, 2.2), 200, -1, 0.95, 0.17, bend=20)
        if x < 1:
            sodium(c, (x + 3.7, 1.9), 0.12)
        else:
            k = 0
            for p in spread(44, x + 0.25, 1.2, x + w - 0.25, y - 0.8, 0.42, 5, 60000):
                if not (x + 0.3 < p[0] < x + 1.85 and 1.7 < p[1] < 2.5):
                    if k % 2:
                        sodium(c, p, 0.12)
                    else:
                        c.circle(p, 0.12, color=EDGE, width=0.9, fill=tint(EDGE, 0.55), layer=MARK)
                        c.segment((p[0] - 0.055, p[1]), (p[0] + 0.055, p[1]), color=EDGE, width=0.9, layer=MARK)
                    k += 1
    words(c, 4.2, 1.9, "sodium ion", pos="right", colour=GREY)
