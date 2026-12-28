from _p8_04 import ATTRACT, FULL, GLASS, GREY, OIL, OILEDGE, REPEL, figure, math, page, quad, words

COLOURS = "real"


def wave(c, y, late, high, colour, x0=8.3, x1=12.4, n=2):
    c.path([(x0 + (x1 - x0) * i / 120, y + high * math.sin(2 * math.pi * (n * i / 120 - late))) for i in range(121)], color=colour, width=1.8)
    c.segment((x0, y), (x1, y), color=GREY, width=0.5)


@figure("p8-04-quarter-wave", size=(0.95 * FULL, 2.45), kind="drawing",
        alt="Left, a glass with a thin coat. A ray of light comes from the upper left. One part turns back at the outer face of the coat, "
            "and another part goes through the coat, turns back at the glass and leaves beside the first. The coat is a quarter of a wave "
            "thick. Right, the two waves: where the first has a crest, the second has a trough, and their sum is almost flat.")
def quarter(c):
    page(c, 0.95 * FULL, 2.45)
    g, h = 1.35, 1.1
    quad(c, 0.2, 0.2, 6.6, g, GLASS, 0.55)
    quad(c, 0.2, g, 6.6, g + h, OIL, 0.75)
    c.segment((0.2, g), (6.6, g), color=GREY, width=1.2)
    c.segment((0.2, g + h), (6.6, g + h), color=OILEDGE, width=1.2)
    words(c, 0.4, 0.75, "glass", pos="right")
    words(c, 0.4, g + h / 2, "coat", pos="right")
    words(c, 0.4, 2.85, "air", pos="right")
    a = (2.6, g + h)
    d, t = 0.42, 0.62                                        # the way to the side for each cm, in the coat and in air
    m = (a[0] + d * h, g)
    b = (m[0] + d * h, g + h)
    high = 2.75
    c.arrow((a[0] - t * high, a[1] + high), a, width=2.0)
    c.arrow(a, (a[0] + t * high, a[1] + high), color=ATTRACT, width=1.8)
    c.path([a, m, b], color=REPEL, width=1.8)
    c.arrow(b, (b[0] + t * high, b[1] + high), color=REPEL, width=1.8)
    words(c, a[0] + t * high - 0.1, a[1] + high + 0.25, "1", colour=ATTRACT)
    words(c, b[0] + t * high + 0.1, a[1] + high + 0.25, "2", colour=REPEL)
    words(c, 1.0, 5.55, "light", pos="right")
    c.arrow((6.8, g), (6.8, g + h), color=GREY, width=0.9, both=True)
    words(c, 5.7, g + h / 2, r"$\lambda/4n$")
    for y, late, amp, colour, name in ((5.0, 0, 0.55, ATTRACT, "1"), (3.35, 0.5, 0.42, REPEL, "2"), (1.5, 0, 0.13, "ink", "sum")):
        wave(c, y, late, amp, colour)
        words(c, 8.15, y, name, pos="left", colour=colour)
    for q in (0.125, 0.625):
        x = 8.3 + 4.1 * q
        c.segment((x, 5.55), (x, 2.93), color=GREY, width=0.7, dash="dashed")
    words(c, 10.35, 0.7, "crest meets trough", colour=GREY)
