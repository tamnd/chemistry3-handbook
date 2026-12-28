from _p8_04 import EDGE, FULL, GREY, MAIN, SEAT, WATER, figure, page, quad, tint, words

COLOURS = "real"
S = 2.6                                                      # cm for each nanometre


def block(c, x, y, a, h, d):
    """A block a wide, h high and d deep, seen from the front and a little from above."""
    p, q = 0.45 * d, 0.32 * d
    quad(c, x, y, x + a, y + h, SEAT, 0.55, MAIN, SEAT)
    c.path([(x, y + h), (x + a, y + h), (x + a + p, y + h + q), (x + p, y + h + q)], closed=True, color=SEAT, width=1.0,
           fill=tint(SEAT, 0.75), layer=MAIN)
    c.path([(x + a, y), (x + a + p, y + q), (x + a + p, y + h + q), (x + a, y + h)], closed=True, color=SEAT, width=1.0,
           fill=tint(SEAT, 0.35), layer=MAIN)


@figure("p8-04-check-lie", size=(0.9 * FULL, 1.75), kind="structure",
        alt="A flat block drawn three times on a line of water. It lies flat on its largest side; it stands on its long edge; it stands on "
            "its short edge. The sides are 0.9, 0.7 and 0.35 nanometres.")
def lie(c):
    page(c, 0.9 * FULL, 1.75)
    y = 0.95
    quad(c, 0.2, 0.3, 11.9, y, WATER, 0.8)
    c.segment((0.2, y), (11.9, y), color=EDGE, width=1.2)
    a, b, h = 0.9 * S, 0.7 * S, 0.35 * S
    for x, w, high, deep, t in ((1.0, a, h, b, ("0.9", "0.35", "0.7")), (5.2, a, b, h, ("0.9", "0.7", "0.35")), (9.3, b, a, h, ("0.7", "0.9", "0.35"))):
        block(c, x, y, w, high, deep)
        words(c, x + w / 2, y - 0.3, t[0])
        words(c, x - 0.12, y + high / 2, t[1], pos="left")
        words(c, x + w + 0.3 * deep + 0.12, y + 0.05 * deep + 0.3, t[2], pos="right")
    words(c, 11.9, 4.2, "in nm", pos="left", colour=GREY)
