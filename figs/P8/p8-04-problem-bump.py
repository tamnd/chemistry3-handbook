from _p8_04 import ATTRACT, EDGE, FULL, GREY, REPEL, SEAT, figure, page, quad, seen, words

COLOURS = "real"


@figure("p8-04-problem-bump", size=(0.8 * FULL, 2.4), kind="particles",
        alt="A square of water from above with the side L and a thick wall on the right. Nine molecules lie in it. One of them has an arrow to the "
            "right wall, marked v x, and an arrow from the wall back to the left, marked minus v x.")
def bump(c):
    page(c, 0.8 * FULL, 2.4)
    x0, y0, a = 1.2, 0.75, 5.0
    quad(c, x0, y0, x0 + a, y0 + a, EDGE, 0.84, edge=EDGE)
    quad(c, x0 + a, y0 - 0.1, x0 + a + 0.25, y0 + a + 0.1, REPEL, 0)
    for p in ((1.9, 5.0), (3.2, 4.6), (5.2, 5.2), (2.2, 1.5), (3.6, 1.3), (5.4, 1.6), (1.8, 3.1), (4.3, 2.1)):
        seen(c, p, 0.16)
    b = (3.2, 3.35)
    seen(c, b, 0.22)
    c.arrow((b[0] + 0.3, 3.45), (x0 + a - 0.08, 3.45), color=SEAT, width=2.0)
    c.arrow((x0 + a - 0.08, 3.1), (b[0] + 1.0, 3.1), color=ATTRACT, width=2.0)
    words(c, 4.8, 3.8, "$v_x$", colour=SEAT)
    words(c, 5.1, 2.72, "$-v_x$", colour=ATTRACT)
    c.arrow((x0, 0.45), (x0 + a, 0.45), color=GREY, width=0.9, both=True)
    words(c, x0 + a / 2, 0.2, "$L$")
    c.arrow((0.85, y0), (0.85, y0 + a), color=GREY, width=0.9, both=True)
    words(c, 0.5, y0 + a / 2, "$L$")
    words(c, 6.75, 4.4, "the wall gets", pos="right", colour=REPEL)
    words(c, 6.75, 3.95, "a bump each time", pos="right", colour=REPEL)
    words(c, 6.75, 2.6, "mass $m$", pos="right")
