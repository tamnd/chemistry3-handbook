from _p8_04 import EDGE, FULL, GREY, MARK, figure, page, pool, sodium, spread, tint, words

COLOURS = "real"
S = 1.9                                                      # cm for each nanometre


@figure("p8-04-salt-avoids-the-top", size=(0.95 * FULL, 1.95), kind="particles",
        alt="Salt water from the side. Sodium and chloride ions are spread in it, but none lies in the top layer of 0.32 nanometres.")
def salt(c):
    page(c, 0.95 * FULL, 1.95)
    y, h = 4.1, 0.32 * S
    pool(c, 0.2, 0.2, 9.6, y)
    c.segment((0.2, y - h), (9.6, y - h), color=GREY, width=0.8, dash="dashed")
    c.arrow((9.85, y - h), (9.85, y), color=GREY, width=0.9, both=True)
    words(c, 9.95, y - h / 2, "0.32 nm", pos="right")
    words(c, 4.9, y - h / 2, "no ions", colour=EDGE)
    for k, p in enumerate(spread(30, 0.45, 0.45, 9.35, y - h - 0.17, 0.72, 2, 90000)):
        if k % 2:
            sodium(c, p, 0.13)
        else:
            c.circle(p, 0.19, color=EDGE, width=0.9, fill=tint(EDGE, 0.55), layer=MARK)
            c.segment((p[0] - 0.08, p[1]), (p[0] + 0.08, p[1]), color=EDGE, width=1.0, layer=MARK)
    sodium(c, (10.1, 2.2), 0.13)
    words(c, 10.4, 2.2, "sodium", pos="right")
    c.circle((10.1, 1.5), 0.19, color=EDGE, width=0.9, fill=tint(EDGE, 0.55), layer=MARK)
    c.segment((10.02, 1.5), (10.18, 1.5), color=EDGE, width=1.0, layer=MARK)
    words(c, 10.4, 1.5, "chloride", pos="right")
